#!/usr/bin/env python3
"""Select, replace and verify owned Podman training stacks using native installers."""
import argparse
import contextlib
import datetime
import fcntl
import getpass
import hashlib
import html
import json
import os
from pathlib import Path
import re
import secrets
import shlex
import shutil
import socket
import stat
from string import Template
import subprocess
import sys
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
LAB_LABEL = 'io.apex-cicd.lab'
STACK_LABEL = 'io.apex-cicd.stack'
DB_IMAGE = 'docker.io/gvenzl/oracle-free@sha256:c8a729fd791c17f34f7b2e5cd4673946f2503d8cbf10c394c1d4c11d52d02f48'
ORDS_IMAGE = 'container-registry.oracle.com/database/ords@sha256:1551b5c51faf47a1e961ddbacf7d75262e686108b165d96c42542f0bae79e6de'
APEX_PINS = {'24.2': 'a7ad0ba94f70b2d581f7dde97fe27cd07afc98c32ecc146d89fd70cce9b76456',
             '26.1': '06df14e7c8465747ee45c36c5a0b09821bf2b244db0e201d3cc44abb0403f023'}
ORDS_CATALOG = {'24.2': ('25.3.0', ORDS_IMAGE), '26.1': ('26.1.1', 'container-registry.oracle.com/database/ords@sha256:e5e8a592e9e1845681b79a99784d443fe788332c1471da3a631c91cb1ebef4b0')}
PASSWORD_KEYS = ('ORACLE_PASSWORD', 'SYS_PASSWORD', 'APEX_ADMIN_PASSWORD', 'ORDS_PASSWORD', 'APEX_REST_PUBLIC_USER_PASSWORD', 'ORDS_PUBLIC_USER_PASSWORD', 'LAB_USER')
# Admission budgets, not a reservation or a guarantee against concurrent growth.
INSTALL_MEMORY_BYTES = 5 * 1024**3
INSTALL_DISK_BYTES = 10 * 1024**3


def require(condition, message):
    if not condition:
        raise ValueError(message)


def identifier(value):
    require(bool(re.fullmatch(r'[a-z][a-z0-9-]{0,23}', value)), 'Use a lowercase lab/stack ID of 1–24 letters, digits or hyphens, starting with a letter.')
    return value


def names(lab, stack):
    identifier(lab); identifier(stack)
    prefix = 'apex' if lab == 'foundation' and stack == 'default' else ('apex-' + stack if lab == 'foundation' else lab + '-' + stack)
    return {'container': [prefix + '-db', prefix + '-ords'],
            'volume': [prefix + '-data', prefix + '-ords-config', prefix + '-images'],
            'network': [prefix + '-net'], 'secret': [prefix + '-db-password']}


def stack_env(args):
    n = names(args.lab, args.stack)
    return dict(APEX_PODMAN_CONNECTION=args.connection, APEX_LAB_ID=args.lab, APEX_STACK_ID=args.stack,
                APEX_DB_CONTAINER=n['container'][0], APEX_ORDS_CONTAINER=n['container'][1],
                APEX_DATA_VOLUME=n['volume'][0], APEX_CONFIG_VOLUME=n['volume'][1], APEX_IMAGES_VOLUME=n['volume'][2],
                APEX_NETWORK=n['network'][0], APEX_DB_SECRET=n['secret'][0], APEX_DB_PORT=str(args.db_port),
                APEX_HTTP_PORT=str(args.http_port), APEX_VERSION=args.apex_version, APEX_DATABASE_VERSION=args.database_version,
                DB_IMAGE=DB_IMAGE, ORDS_IMAGE=getattr(args, 'ords_image', ORDS_CATALOG.get(args.apex_version, ('25.3.0', ORDS_IMAGE))[1]), APEX_ORDS_VERSION=getattr(args, 'ords_version', '25.3.0'))


def validate_versions(database, apex):
    require(database == '23.26.3', 'Unsupported database version; qualified catalog: 23.26.3')
    require(apex in APEX_PINS, 'Unsupported APEX version; qualified catalog: 24.2, 26.1')


def safe_password(value, account=None):
    require(isinstance(value,str) and 0 < len(value.encode('utf-8')) <= 4096 and not any(ord(c)<32 or ord(c)==127 for c in value), 'Use a nonempty single-line password without control characters. Cache update does not change the server password.')
    if account in ('ORACLE_PASSWORD','SYS_PASSWORD','ORDS_PASSWORD','APEX_REST_PUBLIC_USER_PASSWORD','ORDS_PUBLIC_USER_PASSWORD'):
        require('"' not in value, 'Oracle database account passwords cannot contain a double quote.')
    return value


class Cache:
    def __init__(self, path):
        self.path = Path(os.path.abspath(os.path.expanduser(path)))
        home = Path.home().resolve()
        require(self.path.is_relative_to(home), 'Password cache must be under your home directory.')
        for p in (self.path, *self.path.parents):
            require(not p.is_symlink(), 'Password cache path must not use symlinks.')
            require(not (p / '.git').exists(), 'Password cache must be outside Git checkouts.')
        require(not self.path.is_relative_to(ROOT), 'Password cache must be outside the checkout.')
        self._check_file(self.path)

    @staticmethod
    def _check_file(path):
        if path.exists() or path.is_symlink():
            info = path.lstat()
            require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid() and stat.S_IMODE(info.st_mode) == 0o600 and info.st_nlink == 1,
                    'Private cache/lock must be a regular, user-owned, single-link mode 0600 file.')

    @contextlib.contextmanager
    def lock(self):
        # mkdir(parents=True) does not apply mode to intermediate directories.
        missing = [p for p in (self.path.parent, *self.path.parent.parents) if not p.exists()]
        for directory in reversed(missing): directory.mkdir(mode=0o700)
        info = self.path.parent.stat()
        require(info.st_uid == os.getuid() and stat.S_IMODE(info.st_mode) == 0o700, 'Cache parent must be user-owned mode 0700.')
        lockpath = self.path.with_suffix('.lock')
        self._check_file(lockpath)
        fd = os.open(lockpath, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            self._check_file(self.path)
            yield
        finally:
            os.close(fd)

    def read(self):
        self.needs_migration = False
        self._check_file(self.path)
        if not self.path.exists():
            return {'version': 1, 'stacks': {}}
        data = json.loads(self.path.read_text())
        require(isinstance(data, dict) and data.get('version') == 1 and isinstance(data.get('stacks'), dict), 'Malformed password cache; inspect privately before retrying.')
        base = {'ORACLE_PASSWORD','APEX_ADMIN_PASSWORD','ORDS_PASSWORD'}
        separate = {'SYS_PASSWORD','APEX_REST_PUBLIC_USER_PASSWORD'}
        runtime = {'ORDS_PUBLIC_USER_PASSWORD'}
        for value in data['stacks'].values():
            require(isinstance(value, dict) and isinstance(value.get('passwords'), dict), 'Malformed cache record.')
            require(bool(re.fullmatch(r'[0-9]+(?:\.[0-9]+){1,3}', str(value.get('database_version')))) and bool(re.fullmatch(r'[0-9]{2}\.[0-9]{1,2}', str(value.get('apex_version')))), 'Invalid historical cache version fields.')
            require(bool(re.fullmatch(r'[0-9]+(?:\.[0-9]+){2}', str(value.get('ords_version')))) and type(value.get('workspace')) is bool and type(value.get('active')) is bool, 'Invalid cache version/state fields.')
            ports = [value.get('db_port'), value.get('http_port')]
            require(all(type(port) is int and 1024 <= port <= 65535 for port in ports) and ports[0] != ports[1], 'Invalid cached endpoint ports.')
            require(isinstance(value.get('unprovisioned_defaults',{}),dict), 'Malformed unavailable-account history.')
            provided = set(value['passwords'])
            legacy = base | {'LAB_USER'}
            current = base | separate | runtime | ({'LAB_USER'} if value['workspace'] else set())
            layouts = (legacy, base | separate, base | separate | {'LAB_USER'}, base | separate | runtime, base | separate | runtime | {'LAB_USER'})
            require(provided in layouts, 'Malformed account layout; expected checkpoint shared defaults or current available accounts.')
            for k, v in value['passwords'].items(): safe_password(v, k)
            if provided == legacy:
                value['passwords']['SYS_PASSWORD'] = value['passwords']['ORACLE_PASSWORD']
                value['passwords']['APEX_REST_PUBLIC_USER_PASSWORD'] = value['passwords']['ORDS_PASSWORD']
                value['account_migration'] = 'Copied prior shared defaults; independently verify/correct sibling values after any earlier manual rotation.'
                self.needs_migration = True
            if 'ORDS_PUBLIC_USER_PASSWORD' not in value['passwords']:
                value['passwords']['ORDS_PUBLIC_USER_PASSWORD'] = value['passwords']['ORDS_PASSWORD']
                value['account_migration'] = 'Copied prior shared defaults; independently verify/correct sibling values after any earlier manual rotation, including ORDS_PUBLIC_USER after listener rotation.'
                self.needs_migration = True
            if not value['workspace'] and 'LAB_USER' in value['passwords']:
                value.setdefault('unprovisioned_defaults', {})['LAB_USER'] = value['passwords'].pop('LAB_USER')
                self.needs_migration = True
            require(set(value['passwords']) == current, 'Available cache accounts do not match workspace state.')
        return data

    def write(self, data):
        self._check_file(self.path)
        fd, pending = tempfile.mkstemp(prefix='.passwords-', dir=self.path.parent)
        try:
            with os.fdopen(fd, 'w') as stream:
                json.dump(data, stream, indent=2); stream.write('\n'); stream.flush(); os.fsync(stream.fileno())
            os.replace(pending, self.path)
        finally:
            if os.path.exists(pending): os.unlink(pending)


class Podman:
    def __init__(self, connection):
        require(bool(re.fullmatch(r'[A-Za-z0-9_.-]+', connection)), 'Invalid Podman connection name.')
        self.connection = connection

    def run(self, *args, input=None, check=True):
        result = subprocess.run(['podman', '--connection', self.connection, *args], input=input, text=True, capture_output=True)
        if check and result.returncode:
            # Native SQL can contain secret input on errors: callers privately verify it.
            raise RuntimeError('Podman operation failed: ' + ' '.join(args[:3]) + '\n' + result.stderr.strip())
        return result

    def inspect(self, kind, name):
        result = self.run(kind, 'inspect', name, check=False)
        if result.returncode:
            # Distinguish an absent resource from an unavailable engine.
            self.run('info')
            exists = self.run(kind, 'exists', name, check=False) if kind != 'secret' else self.run('secret', 'ls', '--format', '{{.Name}}')
            if kind == 'secret':
                require(name not in exists.stdout.splitlines(), 'Secret inspection failed for an existing object.')
            else:
                require(exists.returncode == 1, 'Resource inspection failed, not a confirmed missing object.')
            return None
        return json.loads(result.stdout)[0]

    def discovered(self, kind, lab):
        if kind == 'secret':
            # This Podman release silently returns no secrets for label filters.
            # Native list + native inspect still supplies the stored label authority.
            candidates = self.run('secret', 'ls', '--format', '{{.Name}}').stdout.split()
            return [name for name in candidates if labels('secret', self.inspect('secret', name)).get(LAB_LABEL) == lab]
        command = ['ps', '-a'] if kind == 'container' else [kind, 'ls']
        return self.run(*command, '--filter', 'label=' + LAB_LABEL + '=' + lab, '--format', '{{.Names}}' if kind == 'container' else '{{.Name}}').stdout.split()


def labels(kind, obj):
    if kind == 'container': return obj.get('Config', {}).get('Labels') or {}
    if kind == 'secret': return obj.get('Spec', {}).get('Labels') or {}
    return obj.get('Labels', obj.get('labels')) or {}


def legacy_owned(objects):
    """Recognize surviving native installer topology, never a name alone."""
    expected = names('foundation', 'default')
    allowed_resources = {(kind, name) for kind, ns in expected.items() for name in ns}
    require(set(objects) <= allowed_resources, 'Unexpected legacy native resource names.')
    db = objects.get(('container', 'apex-db')); ords = objects.get(('container', 'apex-ords'))
    require(db is not None or ords is not None,
            'Ambiguous partial legacy lab: no surviving pinned DB/ORDS container proves ownership. '
            'Unlabelled volumes, networks and secrets will not be deleted on their names alone.')
    anchors = []
    if db is not None:
        require(db.get('ImageName') == DB_IMAGE, 'Legacy database image does not match the qualified installer.')
        require([v.get('Name') for v in db.get('Config', {}).get('Secrets', [])] == ['apex-db-password'], 'Legacy secret topology mismatch.')
        anchors.append((db, {'apex-data': '/opt/oracle/oradata', 'apex-images': '/opt/apex-images'}))
    if ords is not None:
        require(ords.get('ImageName') == ORDS_IMAGE, 'Legacy ORDS image does not match the qualified installer.')
        anchors.append((ords, {'apex-ords-config': '/etc/ords/config', 'apex-images': '/opt/oracle/apex/images'}))
    for obj, mounts in anchors:
        require(all(v.get('Type') == 'volume' for v in obj.get('Mounts', [])), 'Unexpected legacy bind/tmpfs mount.')
        actual = {v.get('Name'): v.get('Destination') for v in obj.get('Mounts', [])}
        require(actual == mounts and set(obj.get('NetworkSettings', {}).get('Networks', {})) == {'apex-net'}, 'Legacy mount/network topology mismatch.')
    inherited = {'io.buildah.version', 'maintainer'}
    for (kind, name), obj in objects.items():
        ls = labels(kind, obj)
        allowed = {k for k in ls if k.startswith('org.opencontainers.image.') or k in inherited} if kind == 'container' else set()
        require(set(ls) <= allowed, 'Unexpected legacy ownership metadata: ' + name)


def cleanup_plan(podman, lab, selected=None, removal=True, receipt=None, retained_networks=None, shared_networks=None):
    """Read and validate the entire deletion set, including consumers, before writes."""
    if receipt:
        require(isinstance(receipt, dict) and all(isinstance(value, dict) and 'stack' in value and 'identity' in value for value in receipt.values()), 'Malformed cleanup receipt.')
        pending_stacks = {value['stack'] for value in receipt.values()}
        require(selected is None or set(selected) == pending_stacks, 'Pending cleanup has a different selection; resume --all or its complete original stack selection.')
        # Discovery filters can hide a replacement with different labels. Inspect
        # every original native name before allowing any further removal.
        for original, value in receipt.items():
            kind, separator, name = original.partition('/')
            require(separator and kind in ('container','volume','network','secret'), 'Invalid native receipt key.')
            expected = names(lab, value['stack'])[kind]
            if kind == 'container': expected += [names(lab,value['stack'])['container'][1]+'-install',names(lab,value['stack'])['container'][1]+'-config']
            require(name in expected, 'Receipt name does not match canonical stack ownership.')
            current = podman.inspect(kind,name)
            require(current is None or native_identity(kind,current) == value['identity'], 'Resource identity changed since cleanup began: ' + name)
    retained_networks = retained_networks or {}
    require(isinstance(retained_networks, dict), 'Malformed retained-network identity record.')
    known_networks = {}
    for name, value in retained_networks.items():
        require(isinstance(value, dict) and value.get('stack') and isinstance(value.get('identity'), dict) and value['identity'].get('id') and
                name in names(lab, value['stack'])['network'], 'Invalid retained-network identity record.')
        if selected is not None and value['stack'] not in selected: continue
        obj = podman.inspect('network', name)
        if obj is None: continue
        require(native_identity('network', obj) == value['identity'],
                'Retained shared network identity changed: ' + name)
        known_networks['network', name] = obj
    objects = {}; stack_for = {}
    for kind in ('container', 'volume', 'network', 'secret'):
        for name in podman.discovered(kind, lab):
            obj = podman.inspect(kind, name); ls = labels(kind, obj)
            if selected is not None and ls.get(STACK_LABEL) not in selected: continue
            stack = identifier(ls.get(STACK_LABEL, ''))
            require(ls.get(LAB_LABEL) == lab and name in (names(lab, stack)[kind] + ([names(lab, stack)['container'][1] + '-install', names(lab, stack)['container'][1] + '-config'] if kind == 'container' else [])), 'Label/name ownership mismatch: ' + name)
            if selected is None or stack in selected:
                objects[kind, name] = obj; stack_for[kind, name] = stack
    if lab == 'foundation' and (selected is None or 'default' in selected):
        legacy = {}
        for kind, ns in names(lab, 'default').items():
            for name in ns:
                obj = podman.inspect(kind, name)
                if (kind, name) in known_networks: continue
                if obj is not None and not ({LAB_LABEL, STACK_LABEL} & labels(kind, obj).keys()): legacy[kind, name] = obj
                elif obj is not None:
                    require(labels(kind, obj).get(LAB_LABEL) == lab and labels(kind, obj).get(STACK_LABEL) == 'default', 'Foreign canonical-name object: ' + name)
        if legacy:
            if not receipt:
                legacy_owned(legacy | {k: v for k, v in known_networks.items() if k[1] == 'apex-net'})
            else:
                require(all((k + '/' + n) in receipt for k, n in legacy), 'Unrecognized partial legacy resources.')
            objects.update(legacy); stack_for.update({key: 'default' for key in legacy})
    # Kept shared networks are outside an interrupted deletion receipt.
    for item in known_networks:
        if receipt and '/'.join(item) not in receipt:
            objects.pop(item, None); stack_for.pop(item, None)
        elif not receipt:
            objects[item] = known_networks[item]
            stack_for[item] = retained_networks[item[1]]['stack']
    if receipt:
        require(all((kind + '/' + name) in receipt for kind, name in objects), 'Finish the pending cleanup before selecting new resources.')
        for (kind, name), obj in objects.items():
            require(native_identity(kind, obj) == receipt[kind + '/' + name]['identity'], 'Resource identity changed since cleanup began: ' + name)
    if not removal:
        return objects, stack_for
    targets = {name for kind, name in objects if kind == 'container'}
    all_names = podman.run('ps', '-a', '--format', '{{.Names}}').stdout.split()
    for name in all_names:
        if name in targets: continue
        obj = podman.inspect('container', name)
        for mount in obj.get('Mounts', []):
            require(('volume', mount.get('Name')) not in objects, 'Untargeted container uses selected volume: ' + name)
        for network in obj.get('NetworkSettings', {}).get('Networks', {}):
            if ('network', network) in objects:
                require(shared_networks is not None, 'Untargeted container uses selected network: ' + name)
                shared_networks[network] = {'stack': stack_for['network', network],
                                           'identity': native_identity('network', objects['network', network])}
        for secret in obj.get('Config', {}).get('Secrets', []):
            require(('secret', secret.get('Name')) not in objects, 'Untargeted container uses selected secret: ' + name)
    if shared_networks is not None:
        for network in shared_networks:
            objects.pop(('network', network), None); stack_for.pop(('network', network), None)
    return objects, stack_for


def machine_read(podman, command):
    """Use native Podman machine SSH for read-only VM resource evidence."""
    result = subprocess.run(['podman', 'machine', 'ssh', podman.connection, command],
                            capture_output=True, text=True, timeout=30)
    require(result.returncode == 0, 'Cannot read VM capacity/diagnostics through podman machine ssh ' +
            podman.connection + '; inspect that machine before installation. No stack cleanup was started.')
    return result.stdout


def capacity_preflight(podman, selected, images=()):
    """Admit before cleanup using native availability and conservative reclaim."""
    info = json.loads(podman.run('info', '--format', 'json').stdout)
    host = info.get('host', {})
    require(int(host.get('cpus', 0)) >= 4, 'Installation requires at least 4 VM CPUs; inspect podman machine inspect ' + podman.connection)
    graph = info.get('store', {}).get('graphRoot', '')
    require(graph.startswith('/') and '..' not in graph.split('/'), 'Native container-storage path unavailable.')
    mem = dict(re.findall(r'^(MemTotal|MemAvailable):\s+(\d+) kB$', machine_read(podman, 'cat /proc/meminfo'), re.M))
    require('MemAvailable' in mem and 'MemTotal' in mem, 'VM MemAvailable is unavailable; cannot admit installation safely.')
    available = int(mem['MemAvailable']) * 1024
    disk_lines = machine_read(podman, 'df -Pk -- ' + shlex.quote(graph)).splitlines()
    require(len(disk_lines) >= 2 and len(disk_lines[-1].split()) >= 4, 'VM free-storage measurement unavailable.')
    disk_free = int(disk_lines[-1].split()[3]) * 1024
    missing_images = []
    for image in images:
        present = podman.run('image', 'exists', image, check=False)
        require(present.returncode in (0, 1), 'Cannot determine pinned image availability before installation.')
        if present.returncode: missing_images.append(image)
    require(not missing_images or disk_free >= INSTALL_DISK_BYTES,
            'Insufficient current VM storage for missing pinned image downloads: need 10 GiB before cleanup. '
            'Future replacement-volume reclaim cannot stage images that must be pulled first.')
    memory_reclaim = disk_reclaim = 0
    for (kind, name), obj in selected.items():
        if kind == 'container' and obj.get('State', {}).get('Running'):
            cgroup = obj.get('State', {}).get('CgroupPath', '')
            require(cgroup.startswith('/') and '..' not in cgroup.split('/'), 'Selected container cgroup unavailable: ' + name)
            # File cache is already represented by MemAvailable: do not count it twice.
            path = '/sys/fs/cgroup' + cgroup + '/memory.stat'
            stats = dict(re.findall(r'^(anon|shmem)\s+(\d+)$', machine_read(podman, 'cat -- ' + shlex.quote(path)), re.M))
            require('anon' in stats and 'shmem' in stats, 'Selected container memory measurement unavailable: ' + name)
            memory_reclaim += int(stats['anon']) + int(stats['shmem'])
        elif kind == 'volume':
            mount = obj.get('Mountpoint', '')
            require(mount.startswith('/') and '..' not in mount.split('/'), 'Selected volume storage path unavailable: ' + name)
            used = machine_read(podman, 'sudo -n du -sk -- ' + shlex.quote(mount)).split()
            require(used and used[0].isdigit(), 'Selected volume storage measurement unavailable: ' + name)
            disk_reclaim += int(used[0]) * 1024
    gib = lambda value: f'{value / 1024**3:.2f} GiB'
    print('PREFLIGHT VM=' + podman.connection + ' available_memory=' + gib(available) +
          ' selected_reclaim_memory=' + gib(memory_reclaim) + ' free_storage=' + gib(disk_free) +
          ' selected_reclaim_storage=' + gib(disk_reclaim), flush=True)
    require(available + memory_reclaim >= INSTALL_MEMORY_BYTES,
            'Insufficient VM memory before installation: ' + gib(available) + ' available + ' + gib(memory_reclaim) +
            ' reclaimable from the selected replacement; need ' + gib(INSTALL_MEMORY_BYTES) +
            '. Inspect podman --connection ' + podman.connection + ' stats --no-stream and VM memory. '
            'Stop only workloads you choose or increase native VM capacity; no stack cleanup was started.')
    require(disk_free + disk_reclaim >= INSTALL_DISK_BYTES,
            'Insufficient VM storage before installation: need ' + gib(INSTALL_DISK_BYTES) +
            ' after selected cleanup; inspect VM df and podman system df. No stack cleanup was started.')
    require(shutil.disk_usage(ROOT).free >= 2 * 1024**3,
            'Insufficient checkout-filesystem space for APEX downloads: need 2 GiB free before installation.')
    print('PREFLIGHT_PASS: CPU, memory, VM storage and download space; selected replacement reclaim only.', flush=True)


def install_failure(podman, args, stage, returncode, started):
    """Correlate native events/kernel OOM evidence without printing raw diagnostics."""
    end = datetime.datetime.now(datetime.timezone.utc).isoformat()
    db, ords = names(args.lab, args.stack)['container']
    targets = (db, ords, ords + '-install', ords + '-config')
    ids = set(); native_exit = None; oom = False; detail = ''
    try:
        for target in targets:
            result = podman.run('events', '--since', started, '--until', end, '--filter', 'container=' + target,
                                '--format', '{{.ID}}|{{.Name}}|{{.Status}}|{{.ContainerExitCode}}', check=False)
            if result.returncode:
                detail = ' Some native container events were unavailable.'
                continue
            for line in result.stdout.splitlines():
                fields = line.split('|')
                if len(fields) == 4 and fields[1] == target and re.fullmatch(r'[a-f0-9]{64}', fields[0]):
                    ids.add(fields[0])
                    if fields[2] == 'died' and fields[3].isdigit() and int(fields[3]): native_exit = int(fields[3])
        utc_time = lambda value: datetime.datetime.fromisoformat(value).strftime('%Y-%m-%d %H:%M:%S UTC')
        kernel = machine_read(podman, 'sudo -n journalctl -k --since ' + shlex.quote(utc_time(started)) +
                              ' --until ' + shlex.quote(utc_time(end)) + ' --no-pager -o cat')
        oom = any('oom-kill:' in line and any(identity in line for identity in ids) for line in kernel.splitlines())
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError):
        detail = ' Native VM event/kernel diagnostics were unavailable.'
    exit_text = str(returncode)
    if native_exit is not None: exit_text += ' native_container_exit=' + str(native_exit)
    if oom:
        reason = 'VM OUT OF MEMORY: kernel OOM evidence matches a container from this installation.'
    elif native_exit == 137 or returncode in (137, -9):
        reason = 'SIGKILL (exit 137); out-of-memory is possible but was not confirmed by matching kernel evidence.'
    else:
        reason = 'Native command failed; inspect the preceding native error and the recorded stage.'
    return ('Native install failed at stage=' + stage + ' exit=' + exit_text + '. ' + reason + detail +
            ' Partial stack and private cached defaults retained. Inspect VM capacity and the selected stack before retrying; '
            'do not use preservation to bypass an occupied failed stack.')


def native_identity(kind, obj):
    if kind == 'volume':
        identity = {k: obj.get(k) for k in ('Name', 'CreatedAt', 'Mountpoint')}
        require(identity['CreatedAt'] is not None, 'Volume creation identity unavailable.')
    else:
        value = obj.get('Id') or obj.get('ID') or obj.get('id')
        require(value is not None, 'Native resource identity unavailable for ' + kind)
        identity = {'id': value}
    identity['labels_sha256'] = hashlib.sha256(json.dumps(labels(kind,obj),sort_keys=True).encode()).hexdigest()
    return identity


def lifecycle_state(podman, lab_id):
    result = json.loads(podman.run('info', '--format', 'json').stdout)
    host, store = result.get('host', {}), result.get('store', {})
    identity = [host.get('hostname'), store.get('graphRoot'), lab_id]
    require(all(identity), 'Native engine identity unavailable for lifecycle lock.')
    digest = hashlib.sha256(json.dumps(identity).encode()).hexdigest()
    return Cache(Path.home() / '.config/apex-cicd/lifecycle' / (digest + '.json'))


def ensure_engine(podman):
    if podman.run('info', check=False).returncode == 0: return
    require(podman.connection == 'apex-cicd' and sys.platform == 'darwin', 'Start the configured Podman engine before retrying.')
    machines = subprocess.run(['podman', 'machine', 'list', '--format', '{{.Name}}'], text=True, capture_output=True, check=True).stdout.split()
    command = ['podman', 'machine', 'start', '--update-connection=false', 'apex-cicd'] if 'apex-cicd' in machines else ['podman', 'machine', 'init', '--cpus', '4', '--memory', '6144', '--disk-size', '30', '--now', '--update-connection=false', 'apex-cicd']
    subprocess.run(command, check=True)
    podman.run('info')


def cleanup_with_receipt(podman, state, state_data, objects, stacks, dry_run=False, lab_id=None):
    stack_ids = set(stacks.values()) | {value['stack'] for value in state_data.get('cleanup_receipt', {}).values()}
    expected = {(kind, name) for stack in stack_ids for kind, ns in names(lab_id, stack).items() for name in ns} if lab_id is not None else set(objects)
    if not dry_run:
        # Downloads and admission probes may take time: reject native replacements.
        for (kind, name), original in objects.items():
            current = podman.inspect(kind, name)
            require(current is None or native_identity(kind, current) == native_identity(kind, original),
                    'Selected resource changed since preflight; inspect again before cleanup: ' + name)
    if not dry_run and not state_data.get('cleanup_receipt'):
        receipt = {kind + '/' + name: {'identity': native_identity(kind, obj), 'stack': stacks[kind, name]} for (kind, name), obj in objects.items()}
        state_data['cleanup_receipt'] = receipt; state.write(state_data)
    apply_cleanup(podman, objects, dry_run, expected=expected, retained_networks=state_data.get('retained_networks'))


def finish_cleanup(state, state_data):
    # Call only after native absence and credential-cache bookkeeping are durable.
    for resource in state_data.get('cleanup_receipt', {}):
        kind, _, name = resource.partition('/')
        if kind == 'network': state_data.get('retained_networks', {}).pop(name, None)
    state_data.pop('cleanup_receipt', None); state.write(state_data)


def deactivate(data, args, removed_stacks):
    for stack in removed_stacks:
        record = data['stacks'].get(args.connection + '/' + args.lab + '/' + stack)
        if record is not None: record['active'] = False


def apply_cleanup(podman, objects, dry_run=False, expected=None, retained_networks=None):
    retained_networks = retained_networks or {}
    expected = set(objects) if expected is None else set(expected) | set(objects)
    deleted = absent = retained_count = 0
    # Validate absent/retained entries before deleting anything. Never silently
    # call an unexpected existing foreign object "already deleted".
    for kind, name in expected - objects.keys():
        obj = podman.inspect(kind, name)
        if obj is None: continue
        retained = retained_networks.get(name) if kind == 'network' else None
        require(retained is not None and native_identity(kind, obj) == retained['identity'],
                'Unexpected existing resource outside cleanup selection: ' + kind + ' ' + name)
    for kind in ('container', 'volume', 'network', 'secret'):
        # ORDS before DB; reverse name order suffices for canonical pairs.
        for k, name in sorted(expected, reverse=True):
            if k != kind: continue
            current = podman.inspect(kind, name)
            if current is None:
                print('ALREADY ABSENT ' + kind + ' ' + name + ' (removed outside this cleanup or never created; no action).', flush=True)
                absent += 1
                continue
            if (kind, name) not in objects:
                retained = retained_networks.get(name) if kind == 'network' else None
                require(retained is not None and native_identity(kind, current) == retained['identity'], 'Retained resource identity changed: ' + name)
                print('RETAINED ' + kind + ' ' + name + ' (shared network; unrelated consumers preserved).', flush=True)
                retained_count += 1
                continue
            require(native_identity(kind, current) == native_identity(kind, objects[kind, name]), 'Resource identity changed before removal: ' + name)
            print(('WOULD REMOVE' if dry_run else 'REMOVE') + ' ' + kind + ' ' + name, flush=True)
            if dry_run: continue
            if kind == 'container':
                # Use the verified immutable ID, never a possibly reused name.
                container_id = native_identity(kind, current)['id']
                stopped = podman.run('stop', '--time', '120', container_id, check=False)
                removed = podman.run('container', 'rm', container_id, check=False) if stopped.returncode == 0 else None
                if removed is None or removed.returncode:
                    remaining = podman.inspect('container', name)
                    if remaining is not None:
                        require(native_identity(kind, remaining) == native_identity(kind, objects[kind, name]),
                                'Container identity changed before forced removal: ' + name)
                        failed = stopped if stopped.returncode else removed
                        error_text = failed.stderr.lower()
                        reason = 'native exit=' + str(failed.returncode)
                        if 'network' in error_text and ('not found' in error_text or 'unable to find network' in error_text):
                            reason += '; native Podman reports a missing referenced network'
                        print('FORCE REMOVE container ' + name + ' (' + reason + '; using verified selected ID).', flush=True)
                        podman.run('container', 'rm', '--force', '--time', '0', container_id)
            else:
                podman.run(kind, 'rm', name)
            require(podman.inspect(kind, name) is None, 'Removed resource still exists: ' + name)
            print('DELETED ' + kind + ' ' + name, flush=True)
            deleted += 1
    if not dry_run:
        for kind, name in objects:
            require(podman.inspect(kind, name) is None, 'Removed resource still exists: ' + name)
    print('CLEANUP_RESULT deleted=' + str(deleted) + ' already_absent=' + str(absent) + ' retained=' + str(retained_count), flush=True)
    print('CLEANUP_' + ('PLAN' if dry_run else 'PASS') + ': ' + str(len(objects)) + ' selected native resources; host history/password cache retained.', flush=True)


def archive_file(version):
    target = ROOT / '.local-apex' / ('apex_' + version + '.zip')
    target.parent.mkdir(exist_ok=True)
    if not target.exists():
        fd, temp = tempfile.mkstemp(prefix='apex-download-', dir=target.parent)
        os.close(fd)
        try:
            print('Downloading Oracle APEX ' + version, flush=True)
            urllib.request.urlretrieve('https://download.oracle.com/otn_software/apex/apex_' + version + '.zip', temp)
            require(hashlib.file_digest(open(temp, 'rb'), 'sha256').hexdigest() == APEX_PINS[version], 'APEX archive checksum mismatch.')
            os.replace(temp, target)
        finally:
            if os.path.exists(temp): os.unlink(temp)
    with target.open('rb') as stream:
        require(hashlib.file_digest(stream, 'sha256').hexdigest() == APEX_PINS[version], 'APEX archive checksum mismatch before cleanup.')
    return target


def key(args): return args.connection + '/' + args.lab + '/' + args.stack


def private_run(command, passwords, expected_lines=(), **kwargs):
    result = subprocess.run(command, capture_output=True, text=True, **kwargs)
    # Never release echoed SQL or arbitrary diagnostics. Validate the original
    # private response first, independent of password substrings/representations.
    output = result.stdout + result.stderr
    lines = [line.strip() for line in output.splitlines()]
    codes = sorted(set(re.findall(r'(?m)^\s*((?:ORA|PLS|SP2)-[0-9]+)', output)))
    missing = any(line not in lines for line in expected_lines)
    if result.returncode or codes or missing:
        known = [line for line in lines if re.fullmatch(r'ORA-20001: Expected APEX [0-9.]+ VALID', line)]
        detail = 'Native codes: ' + ', '.join(codes) if codes else 'Native return code: ' + str(result.returncode)
        if missing: detail += '; required native result was not confirmed'
        raise RuntimeError('Private native check failed (SQL/input/diagnostics omitted). ' + detail + ('\n' + '\n'.join(known) if known else ''))
    allowed = re.compile(r'(?:APEX_REGISTRY_VALID|DATABASE_RELEASE=[0-9.]+|[0-9]+(?:\.[0-9]+){1,5}|APEX_HTTP_READY http://127\.0\.0\.1:[0-9]+/ords/apex_admin APEX=[0-9.]+|APEX_TRAINING_WORKSPACE_READY(?:: E1_DEV_C / LAB_USER)?|APEX_TRAINING_LAB_READY|PRIVATE_(?:ADMIN|USER|DATABASE_VERSION)_OK|SYS|APEX_LISTENER|APEX_REST_PUBLIC_USER|ORDS_PUBLIC_USER)')
    safe = [line for line in lines if allowed.fullmatch(line)]
    if expected_lines: safe.append('PRIVATE_EXPECTED_RESULT_OK')
    return '\n'.join(safe) + ('\n' if safe else '')


@contextlib.contextmanager
def credential_env(args, record):
    env = os.environ.copy(); env.update(stack_env(args))
    for option in ('APEX_REUSE_SHARED_RESOURCES', 'APEX_REUSE_NETWORK', 'APEX_REUSE_NETWORK_ID'):
        env.pop(option, None)
    with tempfile.TemporaryDirectory(prefix='apex-private-') as directory:
        file = Path(directory) / 'credentials.env'
        file.write_text(''.join(k + '=' + shlex.quote(v) + '\n' for k, v in record['passwords'].items()))
        file.chmod(0o600); env['APEX_CREDENTIALS_FILE'] = str(file)
        yield env


def sql_private(args, record, sql, system=False, redact=(), expected_lines=()):
    env = stack_env(args)
    auth = ['/', 'as', 'sysdba']
    if system:
        auth = ['/nolog']
        sql = 'connect SYSTEM/"' + record['passwords']['ORACLE_PASSWORD'] + '"@//host.containers.internal:' + str(args.db_port) + '/FREEPDB1\n' + sql
    content = 'whenever oserror exit failure\nwhenever sqlerror exit failure rollback\nset echo off verify off heading off feedback off pages 0 serveroutput on define off\n' + sql + '\nexit\n'
    return private_run(['podman', '--connection', args.connection, 'exec', '-i', env['APEX_DB_CONTAINER'], 'sqlplus', '-s', *auth], record['passwords'] | {str(i): value for i, value in enumerate(redact)}, input=content, timeout=120, expected_lines=expected_lines)


def password_location(args):
    return os.path.abspath(os.path.expanduser(args.cache))



def password_commands(args, record):
    accounts = [('APEX ADMIN / INTERNAL', 'APEX_ADMIN_PASSWORD'), ('database SYSTEM', 'ORACLE_PASSWORD'),
                ('database SYS (SYSDBA)', 'SYS_PASSWORD'), ('APEX_LISTENER', 'ORDS_PASSWORD'),
                ('APEX_REST_PUBLIC_USER', 'APEX_REST_PUBLIC_USER_PASSWORD'), ('ORDS_PUBLIC_USER', 'ORDS_PUBLIC_USER_PASSWORD')]
    if record.get('workspace'): accounts.insert(1, ('APEX LAB_USER / E1_DEV_C', 'LAB_USER'))
    for label, account in accounts:
        command = ['python3', 'scripts/apex-lab.py', 'password', '--connection', args.connection,
                   '--lab', args.lab, '--stack', args.stack, '--cache', password_location(args), 'get', account]
        yield label, shlex.join(command)


def summary_command(args, *options):
    return shlex.join(['python3', 'scripts/apex-lab.py', 'summary', '--connection', args.connection,
                       '--lab', args.lab, '--stack', args.stack, '--cache', password_location(args), *options])


def write_instance_page(args, record, verified=False, objects=None):
    # Generated metadata snapshot only: never serialize the private record or its
    # passwords. Cache supplies the existing home/path/permission/atomicity guard.
    cache_path = Path(password_location(args))
    suffix = hashlib.sha256((str(cache_path) + '\0' + key(args)).encode()).hexdigest()[:16]
    page = Cache(cache_path.parent / 'instance-pages' / (args.lab + '-' + args.stack + '-' + suffix + '.html'))
    esc = lambda value: html.escape(str(value), quote=True)
    generated = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
    if record:
        browser = 'http://127.0.0.1:' + str(record['http_port']) + '/ords/'
        database = '//127.0.0.1:' + str(record['db_port']) + '/FREEPDB1'
        links = '<a class="button primary" target="_blank" rel="noopener noreferrer" href="' + esc(browser) + '">Open APEX</a><a class="button" target="_blank" rel="noopener noreferrer" href="' + esc(browser + 'apex_admin') + '">Administration Services</a>'
        versions = 'Recorded selection: Database ' + record['database_version'] + ' / APEX ' + record['apex_version'] + ' / ORDS ' + record['ords_version']
        state = ('Native SQL/HTTP/private-account verification passed during this command. This is a timestamped snapshot, not a live health monitor.' if verified else
                 'Cached connection details only. This command did not verify the VM, installed versions, service readiness or passwords. Partial installation and external changes can make these hints stale.')
        if not record['active']: state += ' The cache marks this instance removed; credentials are historical.'
        accounts = ''.join('<article class="account"><h3>' + esc(label) + '</h3><button class="copy" data-copy="password-' + str(i) + '">Copy command</button><pre><code id="password-' + str(i) + '">' + esc(command) + '</code></pre></article>' for i, (label, command) in enumerate(password_commands(args, record)))
        cache_record = "stacks[" + repr(key(args)) + "].passwords"
    else:
        browser = database = 'Unavailable: no cached instance record'
        links = ''; versions = 'Installed versions are not established'
        state = 'Native resources exist, but this cache has no record for the instance. Requested installation ports do not establish its actual endpoints or credentials.'
        accounts = '<p>No selected credential record is available. Inspect the instance and select its original cache; no password values or credentials were inferred.</p>'
        cache_record = 'No record for ' + key(args)
    inventory = ''
    if objects:
        inventory = '<section><h2>Resources observed during this command</h2><ul>' + ''.join('<li><strong>' + esc(kind) + '</strong> ' + esc(name) + '</li>' for kind, name in sorted(objects)) + '</ul><p>Names and presence alone do not prove ownership or readiness.</p></section>'
    template = Template((ROOT / 'scripts/apex-instance-page.html').read_text())
    content = template.substitute(instance=esc(key(args)),connection=esc(args.connection),lab=esc(args.lab),stack=esc(args.stack),generated=esc(generated),
                                  state=esc(state),versions=esc(versions),browser=esc(browser),database=esc(database),links=links,
                                  cache=esc(cache_path),cache_record=esc(cache_record),accounts=accounts,inventory=inventory,
                                  regenerate=esc(summary_command(args)),no_html=esc(summary_command(args, '--no-html')),checkout=esc(ROOT))
    with page.lock():
        fd, pending = tempfile.mkstemp(prefix='.instance-page-', dir=page.path.parent)
        try:
            with os.fdopen(fd, 'w') as stream:
                stream.write(content); stream.flush(); os.fsync(stream.fileno())
            os.replace(pending, page.path)
        finally:
            if os.path.exists(pending): os.unlink(pending)
    return page.path


def instance_page(args, record, verified=False, objects=None):
    if getattr(args, 'no_html', False):
        print('HTML_SUMMARY_DISABLED: existing saved pages are retained.', flush=True)
        return
    try:
        page = write_instance_page(args, record, verified=verified, objects=objects)
    except (OSError, ValueError, KeyError) as error:
        message = 'HTML summary could not be saved: ' + str(error) + '. Stack state is unchanged by this document failure; regenerate with: ' + summary_command(args)
        if args.command == 'summary': raise RuntimeError(message) from error
        print('HTML_SUMMARY_WARNING: ' + message, file=sys.stderr, flush=True)
        return
    print('HTML_SUMMARY: ' + str(page), flush=True)
    print('  Open or print: ' + page.as_uri(), flush=True)
    print('  Regenerate without installing: ' + summary_command(args), flush=True)


def connection_summary(args, record, verified=False):
    print('\nINSTANCE_SUMMARY ' + key(args), flush=True)
    print('\nCONNECTION DETAILS', flush=True)
    print('  Podman connection: ' + args.connection, flush=True)
    print('  Browser/HTTP: http://127.0.0.1:' + str(record['http_port']) + '/ords/', flush=True)
    print('  Database connection for SQLcl or SQL*Plus: //127.0.0.1:' + str(record['db_port']) + '/FREEPDB1', flush=True)
    print('  Database listener uses Oracle Net; do not use HTTP/curl on the database port.', flush=True)
    print('\nPASSWORD FILE AND RECORD', flush=True)
    print('  Password file (private, mode 0600): ' + password_location(args), flush=True)
    print('  Password record: stacks[' + repr(key(args)) + '].passwords', flush=True)
    print('\nPASSWORD RETRIEVAL', flush=True)
    print('  Retrieve a password only in a private interactive terminal (values omitted here).', flush=True)
    print('  Run retrieval commands from this checkout root; never record, redirect or share their secret output.', flush=True)
    for label, command in password_commands(args, record):
        print('\n  ' + label, flush=True)
        print('    ' + command, flush=True)
    print('', flush=True)
    instance_page(args, record, verified=verified)


def existing_stack_summary(args, objects, record, pending):
    print('STACK_EXISTS ' + key(args) + ': no stack resources changed; installation skipped.', flush=True)
    for (kind, name), obj in sorted(objects.items()):
        print('  Existing ' + kind + ': ' + name, flush=True)
        if kind == 'container':
            status = obj.get('State', {}).get('Status', 'unknown')
            image = obj.get('Config', {}).get('Image') or obj.get('ImageName') or obj.get('Image', 'unknown')
            print('    Native status: ' + str(status) + '; image: ' + str(image), flush=True)
            bindings = obj.get('HostConfig', {}).get('PortBindings') or {}
            for port, values in sorted(bindings.items()):
                for value in values or []:
                    print('    Native published port: ' + str(value.get('HostIp') or '*') + ':' +
                          str(value.get('HostPort', '?')) + ' -> ' + port, flush=True)
        elif kind == 'volume':
            print('    Persistent Podman volume; survives container deletion.', flush=True)
        elif kind == 'secret':
            print('    Podman secret; separate from the private home password file.', flush=True)
    if record:
        print('  Cached properties (not live-verified): Database=' + record['database_version'] +
              ' APEX=' + record['apex_version'] + ' ORDS=' + record['ords_version'] +
              '; active flag=' + str(record['active']) + '; workspace=' + str(record.get('workspace', False)), flush=True)
        print('  Connection/password hints below are cached; partial installation or external changes may invalidate them.', flush=True)
        connection_summary(args, record)
    else:
        print('  No password record for this instance in ' + password_location(args) +
              '; connection ports/passwords cannot be inferred from requested install options.', flush=True)
        instance_page(args, None, objects=objects)
    if pending:
        print('  Pending cleanup selection: ' + ', '.join(sorted(pending)) +
              '. Resume that original selection; no pending cleanup was resumed by this inspection.', flush=True)
    print('  To discard and reinstall ONLY ' + args.lab + '/' + args.stack +
          ', rerun the installation command with --replace. Other stacks remain.', flush=True)
    print('  --replace still requires verified ownership; it does not delete foreign resources.', flush=True)


def verify(args, record):
    # Metadata selects expectations; all success claims come from native readback.
    require(record['active'], 'Selected stack was removed; cached values are historical.')
    require(not getattr(args, 'workspace', False) or record.get('workspace'), 'Selected stack has no Foundation workspace; initialize through the Foundation wrapper.')
    args.db_port = record['db_port']; args.http_port = record['http_port']
    expected_apex = getattr(args, 'expect_apex', None) or record['apex_version']
    args.apex_version = expected_apex; args.database_version = record['database_version']; args.ords_version = record['ords_version']
    with credential_env(args, record) as env:
        result = private_run(['bash', 'scripts/apex-verify.sh'], record['passwords'], cwd=ROOT, env=env, timeout=180, expected_lines=('APEX_REGISTRY_VALID',))
        print(result.strip(), flush=True)
    database_check = "declare v varchar2(100); begin select version_full into v from product_component_version where product like 'Oracle%'; if v not like '" + record['database_version'] + ".%' then raise_application_error(-20452,'Database version mismatch'); end if; end;\n/\nprompt PRIVATE_DATABASE_VERSION_OK"
    sql_private(args, record, database_check, system=True, expected_lines=('PRIVATE_DATABASE_VERSION_OK',))
    checks = "alter session set container=FREEPDB1;\ndeclare valid_password boolean; begin\n apex_util.set_security_group_id(10);\n valid_password := apex_util.is_login_password_valid('ADMIN','" + record['passwords']['APEX_ADMIN_PASSWORD'].replace("'", "''") + "'); if valid_password is null or not valid_password then raise_application_error(-20450,'Cached APEX ADMIN password rejected'); end if;\nend;\n/\nprompt PRIVATE_ADMIN_OK"
    require('PRIVATE_ADMIN_OK' in sql_private(args, record, checks, expected_lines=('PRIVATE_ADMIN_OK',)), 'APEX ADMIN authentication not confirmed.')
    # Keep initially shared defaults separate when an operator changes one account.
    for account, cache_key, role in (('SYS','SYS_PASSWORD',' as sysdba'), ('APEX_LISTENER','ORDS_PASSWORD',''), ('APEX_REST_PUBLIC_USER','APEX_REST_PUBLIC_USER_PASSWORD',''), ('ORDS_PUBLIC_USER','ORDS_PUBLIC_USER_PASSWORD','')):
        command = 'connect ' + account + '/"' + record['passwords'][cache_key] + '"@//host.containers.internal:' + str(args.db_port) + '/FREEPDB1' + role + '\nselect user from dual;'
        output = private_run(['podman', '--connection', args.connection, 'exec', '-i', stack_env(args)['APEX_DB_CONTAINER'], 'sqlplus', '-s', '/nolog'], record['passwords'], input='whenever sqlerror exit failure\nset define off\n' + command + '\nexit\n', timeout=60, expected_lines=(account,))
        require(account in output, 'Cached database account authentication not confirmed.')
        print('PRIVATE_CACHED_ACCOUNT_OK ' + account, flush=True)
    if record.get('workspace'):
        password = record['passwords']['LAB_USER'].replace("'", "''")
        sql = "alter session set container=FREEPDB1;\ndeclare valid_password boolean; begin\n apex_util.set_security_group_id(apex_util.find_security_group_id('E1_DEV_C'));\n valid_password := apex_util.is_login_password_valid('LAB_USER','" + password + "'); if valid_password is null or not valid_password then raise_application_error(-20451,'Cached LAB_USER password rejected'); end if;\nend;\n/\nprompt PRIVATE_USER_OK"
        require('PRIVATE_USER_OK' in sql_private(args, record, sql, expected_lines=('PRIVATE_USER_OK',)), 'LAB_USER authentication not confirmed.')
        with credential_env(args, record) as env:
            print(private_run(['python3', 'docs/training/scripts/provision-apex-workspace.py', '--check'], record['passwords'], env=env, cwd=ROOT, timeout=120, expected_lines=('APEX_TRAINING_WORKSPACE_READY: E1_DEV_C / LAB_USER',)).strip())
    ords = Podman(args.connection).run('exec', stack_env(args)['APEX_ORDS_CONTAINER'], 'ords', '--version').stdout
    version = re.search(r'Oracle REST Data Services ([0-9.]+\.r[0-9]+)', ords)
    require(version is not None and version[1].split('.r')[0] == record['ords_version'], 'Expected compatible ORDS ' + record['ords_version'])
    print('PRIVATE_PASSWORDS_OK (values omitted); ORDS=' + version[1])
    if record.get('workspace'): print('APEX_TRAINING_LAB_READY')
    print('STACK_READY ' + key(args) + ' Database=' + record['database_version'] + ' APEX=' + record['apex_version'] + ' ORDS=' + record['ords_version'] + ' http://127.0.0.1:' + str(args.http_port) + '/ords/ //127.0.0.1:' + str(args.db_port) + '/FREEPDB1', flush=True)
    connection_summary(args, record, verified=True)


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    commands = result.add_subparsers(dest='command', required=True)
    for command in ('init', 'cleanup', 'list', 'verify', 'password', 'summary'):
        p = commands.add_parser(command)
        p.add_argument('--connection', default='apex-cicd')
        p.add_argument('--lab', type=identifier, default='foundation')
        p.add_argument('--cache', default=str(Path.home() / '.config/apex-cicd/passwords.json'))
        if command in ('init', 'verify', 'password', 'summary'): p.add_argument('--stack', type=identifier, default='default')
        if command in ('init', 'verify', 'summary'):
            p.add_argument('--no-html', action='store_true', help='Skip default HTML instance-page generation; leave existing saved pages untouched.')
        if command == 'init':
            p.add_argument('--database-version', default='23.26.3')
            p.add_argument('--apex-version', default='24.2')
            p.add_argument('--db-port', type=int, default=1521)
            p.add_argument('--http-port', type=int, default=8080)
            action = p.add_mutually_exclusive_group()
            action.add_argument('--replace', action='store_true',
                                help='Replace only the selected --stack and its data. Without this option, report an existing stack and leave it unchanged.')
            action.add_argument('--delete', '--destroy', dest='delete', action='store_true',
                                help='Delete only the selected --stack and its persisted data through guarded cleanup; do not install it again.')
            p.add_argument('--dry-run', action='store_true', help='With --delete/--destroy, print the guarded cleanup plan without deletion.')
            p.add_argument('--workspace', action='store_true')
        elif command == 'cleanup':
            which = p.add_mutually_exclusive_group(required=True)
            which.add_argument('--all', action='store_true')
            which.add_argument('--stack', type=identifier, action='append')
            p.add_argument('--dry-run', action='store_true')
        elif command == 'verify':
            p.add_argument('--expect-apex', choices=APEX_PINS)
            p.add_argument('--workspace', action='store_true', help='Require the Foundation workspace/account.')
        elif command == 'password':
            p.add_argument('action', choices=('get', 'update'))
            p.add_argument('account', choices=PASSWORD_KEYS)
            p.add_argument('--stdin', action='store_true', help='Read one password from protected stdin (update only).')
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    if args.command == 'init':
        if args.delete:
            # The setup wrapper accepts --install ... --delete/--destroy as a
            # selected cleanup request, never as deletion followed by install.
            args.command = 'cleanup'
            args.stack = [args.stack]
            args.all = False
        else:
            require(not args.dry_run, '--dry-run requires --delete/--destroy on initialization; use standalone cleanup for other removal plans.')
    cache = Cache(args.cache)
    if args.command == 'summary':
        # Offline regeneration from private cached metadata, not a native check.
        with cache.lock():
            record = cache.read()['stacks'].get(key(args))
            require(record is not None, 'No cached instance; select the original connection/lab/stack/cache before generating a page.')
            connection_summary(args, record)
        return
    if args.command == 'init':
        validate_versions(args.database_version, args.apex_version)
        args.ords_version, args.ords_image = ORDS_CATALOG[args.apex_version]
        require(1024 <= args.db_port <= 65535 and 1024 <= args.http_port <= 65535 and args.db_port != args.http_port, 'Select distinct unprivileged ports 1024–65535.')
    podman = Podman(args.connection)
    if args.command == 'init': ensure_engine(podman)
    elif args.command != 'password': podman.run('info')
    # Canonical engine/lab lock is independent of every selectable credential cache.
    state = lifecycle_state(podman, args.lab) if args.command != 'password' else None
    with contextlib.ExitStack() as locks:
        if state is not None: locks.enter_context(state.lock())
        locks.enter_context(cache.lock())
        state_data = state.read() if state is not None else None
        receipt = state_data.get('cleanup_receipt') if state_data is not None else None
        data = cache.read()
        if cache.needs_migration:
            cache.write(data)
            print('CACHE_LAYOUT_UPDATED: prior values retained; verify independent accounts privately after earlier rotation.', file=sys.stderr)
        if args.command == 'password':
            record = data['stacks'].get(key(args)); require(record is not None, 'No cached stack; select the correct connection/lab/stack.')
            require(args.account in record['passwords'], 'This account was not provisioned for the selected stack.')
            if not record['active']: print('Historical cache: selected stack was removed.', file=sys.stderr)
            if args.action == 'get':
                require(sys.stdout.isatty(), 'Password retrieval requires a private interactive terminal; never redirect into logs.')
                print(record['passwords'][args.account]); return
            require(record['active'], 'Cannot update a removed stack record.')
            if args.stdin:
                value = sys.stdin.readline().rstrip('\r\n')
            else:
                require(sys.stdin.isatty(), 'Use a private terminal for the hidden password prompt.')
                value = getpass.getpass('New cached password (change the server password first): ')
                require(value == getpass.getpass('Confirm: '), 'Passwords differ.')
            record['passwords'][args.account] = safe_password(value,args.account); cache.write(data)
            print('CACHE_UPDATED: server password unchanged; run verify privately.'); return
        if args.command == 'verify':
            record = data['stacks'].get(key(args)); require(record is not None, 'No cache record for this stack.')
            verify(args, record); return
        if args.command in ('list', 'cleanup'):
            selected = set(args.stack) if args.command == 'cleanup' and args.stack else None
            objects, stacks = cleanup_plan(podman, args.lab, selected, removal=args.command == 'cleanup', receipt=receipt,
                                           retained_networks=state_data.get('retained_networks'))
            if args.command == 'list':
                for (kind, name), stack in sorted(stacks.items()): print(stack + ' ' + kind + ' ' + name)
                print('READ_ONLY_INVENTORY: ' + str(len(objects)) + ' resources'); return
            cleanup_with_receipt(podman, state, state_data, objects, stacks, args.dry_run, lab_id=args.lab)
            if not args.dry_run:
                removed = set(stacks.values()) | {value['stack'] for value in state_data.get('cleanup_receipt', {}).values()}
                deactivate(data, args, removed); cache.write(data)
                finish_cleanup(state, state_data)
            return
        # Inspect the selected native names before any cleanup planning/download.
        # An existing or partially deleted stack is informative unless --replace
        # explicitly authorizes replacement of this one stack.
        n = names(args.lab, args.stack)
        n['container'] += [n['container'][1] + '-install', n['container'][1] + '-config']
        existing = {}
        for kind, ns in n.items():
            for name in ns:
                obj = podman.inspect(kind, name)
                if obj is not None: existing[kind, name] = obj
        if receipt:
            require(isinstance(receipt, dict) and all(isinstance(value, dict) and 'stack' in value and 'identity' in value for value in receipt.values()), 'Malformed cleanup receipt.')
        pending = {value['stack'] for value in (receipt or {}).values()}
        if not args.replace and (existing or pending):
            existing_stack_summary(args, existing, data['stacks'].get(key(args)), pending)
            return
        shared_networks = {}
        replacing = args.replace
        all_objects, all_stacks = cleanup_plan(podman, args.lab, selected={args.stack},
                                               removal=replacing, receipt=receipt,
                                               retained_networks=state_data.get('retained_networks'),
                                               shared_networks=shared_networks if replacing else None)
        selected = all_objects if replacing else {}
        # Re-read after ownership planning: external native clients do not take
        # our lock. Never rely on the earlier reporting snapshot for mutation.
        current = {}
        for kind, ns in n.items():
            for name in ns:
                obj = podman.inspect(kind, name)
                if obj is not None: current[kind, name] = obj
        if current and not args.replace:
            existing_stack_summary(args, current, data['stacks'].get(key(args)), pending)
            return
        collisions = []
        for (kind, name), obj in current.items():
            kept = (shared_networks | state_data.get('retained_networks', {})).get(name) if kind == 'network' and replacing else None
            reuse = kept is not None and native_identity(kind, obj) == kept['identity']
            if (kind, name) not in selected and not reuse: collisions.append((kind, name))
        require(not collisions, 'Selected resources have unproven ownership: ' +
                ', '.join(kind + ' ' + name for kind, name in collisions) +
                '. --replace never authorizes deleting a foreign resource. No stack cleanup was started.')
        # Existing published ports are allowed only when their container is selected.
        released_ports = set()
        for (kind, name), obj in selected.items():
            if kind == 'container':
                for bindings in (obj.get('HostConfig', {}).get('PortBindings') or {}).values():
                    for binding in bindings or []: released_ports.add(int(binding['HostPort']))
        for port in (args.db_port, args.http_port):
            with socket.socket() as test:
                occupied = test.connect_ex(('127.0.0.1', port)) == 0
            require(not occupied or port in released_ports, 'Loopback port is in use by an untargeted workload: ' + str(port))
        # Admission precedes downloads, resource deletion and database creation.
        capacity_preflight(podman, selected, (DB_IMAGE, args.ords_image))
        archive = archive_file(args.apex_version)
        # Download/pull before destructive cleanup. Pins are immutable and verified.
        podman.run('pull', DB_IMAGE); podman.run('pull', args.ords_image)
        # Pulls/downloads can consume space; remeasure before any removal.
        capacity_preflight(podman, selected, (DB_IMAGE, args.ords_image))
        if shared_networks:
            for name, value in shared_networks.items():
                obj = podman.inspect('network', name)
                require(obj is not None and native_identity('network', obj) == value['identity'],
                        'Shared network identity changed during preflight; no cleanup started: ' + name)
            state_data.setdefault('retained_networks', {}).update(shared_networks)
            state.write(state_data)
            for name in sorted(shared_networks):
                print('RETAIN_SHARED_NETWORK ' + name + ': unrelated consumers keep their existing connection; owned stack data will be replaced.', flush=True)
        if args.replace:
            print('REPLACE_SELECTED_STACK ' + args.lab + '/' + args.stack + ': deleting its containers, volumes and secret; other stacks preserved.', flush=True)
        else:
            print('CREATE_SELECTED_STACK ' + args.lab + '/' + args.stack + ': selected name is unused; other stacks preserved.', flush=True)
        if selected or receipt:
            cleanup_with_receipt(podman, state, state_data, selected, all_stacks, lab_id=args.lab)
            removed = set(all_stacks.values()) | {value['stack'] for value in state_data.get('cleanup_receipt', {}).values()}
            deactivate(data, args, removed); cache.write(data)
            finish_cleanup(state, state_data)
        record = dict(active=True, database_version=args.database_version, apex_version=args.apex_version, ords_version=args.ords_version,
                      db_port=args.db_port, http_port=args.http_port, workspace=args.workspace,
                      passwords={k: 'Aa1_' + secrets.token_hex(18) for k in PASSWORD_KEYS if k != 'LAB_USER' or args.workspace})
        record['passwords']['SYS_PASSWORD'] = record['passwords']['ORACLE_PASSWORD']
        record['passwords']['APEX_REST_PUBLIC_USER_PASSWORD'] = record['passwords']['ORDS_PASSWORD']
        record['passwords']['ORDS_PUBLIC_USER_PASSWORD'] = record['passwords']['ORDS_PASSWORD']
        data['stacks'][key(args)] = record; cache.write(data)
        print('PASSWORDS_SAVED: private file ' + password_location(args) + '; record ' + key(args) + '; values omitted. Retained even if native installation fails.', flush=True)
        instance_page(args, record)
        with credential_env(args, record) as env:
            network_name = names(args.lab, args.stack)['network'][0]
            kept = state_data.get('retained_networks', {}).get(network_name) if replacing else None
            if kept:
                obj = podman.inspect('network', network_name)
                require(obj is not None and native_identity('network', obj) == kept['identity'], 'Shared network identity changed before installation.')
                env['APEX_REUSE_NETWORK'] = '1'
                env['APEX_REUSE_NETWORK_ID'] = kept['identity']['id']
            env['APEX_ARCHIVE'] = str(archive)
            logdir = ROOT / '.local-apex' / 'install-logs'; logdir.mkdir(exist_ok=True)
            env['APEX_INSTALL_LOG'] = str(logdir / (args.lab + '-' + args.stack + '-apex.log'))
            print('NATIVE_INSTALL ' + key(args), flush=True)
            stage = 'starting-native-installer'
            started = datetime.datetime.now(datetime.timezone.utc).isoformat()
            with subprocess.Popen(['bash', 'scripts/apex-install.sh'], env=env, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as process:
                for line in process.stdout:
                    marker = re.fullmatch(r'NATIVE_STAGE=([a-z-]+)\s*', line)
                    if marker: stage = marker[1]
                    for password in record['passwords'].values(): line = line.replace(password, '[REDACTED]')
                    print(line, end='', flush=True)
                returncode = process.wait()
                if returncode:
                    raise RuntimeError(install_failure(podman, args, stage, returncode, started))
            if args.workspace:
                print(private_run(['python3', 'docs/training/scripts/provision-apex-workspace.py', '--password-stdin'], record['passwords'], input=record['passwords']['LAB_USER'] + '\n', env=env, cwd=ROOT, timeout=120, expected_lines=('APEX_TRAINING_WORKSPACE_READY: E1_DEV_C / LAB_USER',)).strip())
        verify(args, record)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        sys.exit(1)
