"""Focused E.31 assertions. Doubles here do not establish native integration."""
import contextlib
import copy
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('apex_lab', ROOT / 'scripts/apex-lab.py')
lab = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab)


def refuses(call):
    try: call()
    except (ValueError, RuntimeError, SystemExit): return
    raise AssertionError('Expected refusal')


class FakePodman:
    def __init__(self, objects): self.objects = copy.deepcopy(objects); self.mutations = []
    def discovered(self, kind, name):
        return [n for (k, n), obj in self.objects.items() if k == kind and lab.labels(k, obj).get(lab.LAB_LABEL) == name]
    def inspect(self, kind, name): return self.objects.get((kind, name))
    def run(self, *args, **kw):
        if args[:2] == ('ps', '-a'):
            return subprocess.CompletedProcess(args, 0, '\n'.join(n for (k, n) in self.objects if k == 'container'), '')
        self.mutations.append(args)
        if args[0] == 'stop': pass
        elif args[1] == 'rm':
            target = args[-1]
            name = next((name for (kind, name), obj in self.objects.items()
                         if kind == args[0] and (name == target or obj.get('Id') == target)), target)
            del self.objects[args[0], name]
        else: raise AssertionError(args)
        return subprocess.CompletedProcess(args, 0, '', '')


def fixture(labname='e31test', stack='alpha', labelled=True):
    out = {}; n = lab.names(labname, stack)
    for kind, ns in n.items():
        for name in ns:
            ls = {lab.LAB_LABEL: labname, lab.STACK_LABEL: stack} if labelled else {'org.opencontainers.image.authors': 'synthetic'} if kind == 'container' else {}
            out[kind, name] = {'Config': {'Labels': ls}, 'Mounts': [], 'NetworkSettings': {'Networks': {}}} if kind == 'container' else {'Spec': {'Labels': ls}} if kind == 'secret' else {'Labels': ls}
    db = out['container', n['container'][0]]; ords = out['container', n['container'][1]]
    db['ImageName'] = lab.DB_IMAGE; ords['ImageName'] = lab.ORDS_IMAGE
    for obj, mounts in [(db, [(n['volume'][0], '/opt/oracle/oradata'), (n['volume'][2], '/opt/apex-images')]),
                        (ords, [(n['volume'][1], '/etc/ords/config'), (n['volume'][2], '/opt/oracle/apex/images')])]:
        obj['Mounts'] = [dict(Type='volume', Name=name, Destination=dest) for name, dest in mounts]
        obj['NetworkSettings']['Networks'] = {n['network'][0]: {}}
    db['Config']['Secrets'] = [{'Name': n['secret'][0]}]
    for (kind, name), obj in out.items():
        if kind == 'volume': obj.update(Name=name, CreatedAt='synthetic-initial', Mountpoint='/synthetic/'+name)
        else: obj['Id'] = 'synthetic-' + name
    return out


def selection():
    # New PO contract: no implicit removal; --replace targets only one stack.
    class PlanBoundary(Exception): pass
    with patch.object(lab, 'Cache') as cache, patch.object(lab, 'Podman') as engine, \
         patch.object(lab, 'ensure_engine'), patch.object(lab, 'lifecycle_state') as state, \
         patch.object(lab, 'cleanup_plan', side_effect=PlanBoundary) as plan:
        cache.return_value.needs_migration = False
        cache.return_value.read.return_value = {'version': 1, 'stacks': {}}
        state.return_value.read.return_value = {'version': 1, 'stacks': {}}
        engine.return_value.inspect.return_value = None
        for flags, removal in [([], False), (['--replace'], True)]:
            try: lab.main(['init', '--stack', 'another', *flags])
            except PlanBoundary: pass
            else: raise AssertionError('Expected to reach the ownership planner')
            assert plan.call_args.kwargs['selected'] == {'another'}
            assert plan.call_args.kwargs['removal'] is removal
        # Any surviving canonical object produces informative output, never a
        # destructive plan or download without explicit replacement.
        plan.reset_mock()
        engine.return_value.inspect.side_effect = lambda kind, name: ({'Name': name} if kind == 'volume' else None)
        with patch.object(lab, 'archive_file') as archive, patch.object(lab, 'capacity_preflight') as capacity, contextlib.redirect_stdout(io.StringIO()) as output:
            lab.main(['init', '--stack', 'another', '--no-html'])
        assert 'STACK_EXISTS apex-cicd/foundation/another' in output.getvalue()
        assert 'Persistent Podman volume' in output.getvalue() and '--replace' in output.getvalue()
        assert 'No password record' in output.getvalue()
        plan.assert_not_called(); archive.assert_not_called(); capacity.assert_not_called()
    default = lab.parser().parse_args(['init'])
    assert default.replace is False and default.database_version == '23.26.3' and default.apex_version == '24.2'
    selected = lab.parser().parse_args(['init', '--lab', 'e31test', '--stack', 'beta', '--db-port', '31522', '--http-port', '38081', '--apex-version', '26.1', '--workspace'])
    env = lab.stack_env(selected)
    assert env['DB_IMAGE']==lab.DB_IMAGE and env['ORDS_IMAGE']==lab.ORDS_CATALOG['26.1'][1]
    assert env['APEX_DB_CONTAINER'] == 'e31test-beta-db' and env['APEX_HTTP_PORT'] == '38081' and env['APEX_VERSION'] == '26.1'
    for bad in ('', '../apex', '-force', 'A', 'x;touch y', 'x' * 25): refuses(lambda: lab.identifier(bad))
    for db, apex in [('latest', '24.2'), ('23.26.3', 'latest')]: refuses(lambda: lab.validate_versions(db, apex))
    for apex in lab.APEX_PINS: lab.validate_versions('23.26.3', apex)
    # Refusal occurs before archive download or any native call/cache lock.
    with patch.object(lab, 'archive_file') as archive, patch.object(lab, 'Podman') as podman:
        refuses(lambda: lab.main(['init', '--database-version', 'latest']))
        archive.assert_not_called(); podman.assert_not_called()
    # Execute real helper argument routing with a native subprocess double.
    ws_spec = importlib.util.spec_from_file_location('workspace', ROOT / 'docs/training/scripts/provision-apex-workspace.py')
    ws = importlib.util.module_from_spec(ws_spec); ws_spec.loader.exec_module(ws)
    ok = subprocess.CompletedProcess([], 0, 'APEX_TRAINING_WORKSPACE_READY', '')
    with patch.dict(os.environ, env), patch.object(sys, 'argv', ['provision-apex-workspace.py', '--check']), patch.object(ws.subprocess, 'run', return_value=ok) as run, contextlib.redirect_stdout(io.StringIO()):
        ws.main()
        command = run.call_args.args[0]
        assert command[2] == selected.connection and 'e31test-beta-db' in command and 'apex-db' not in command
    wrapper = (ROOT / 'docs/training/scripts/setup-apex-lab.sh').read_text()
    assert 'exec python3 scripts/apex-lab.py init --workspace "$@"' in wrapper
    assert 'exec python3 scripts/apex-lab.py verify --workspace "$@"' in wrapper
    # A hostile/stale inherited image setting cannot cross the adapter boundary.
    source = ROOT/'scripts/apex-images.env'
    with patch.dict(os.environ, {'DB_IMAGE':'synthetic-foreign-db','ORDS_IMAGE':'synthetic-foreign-ords'}):
        inherited=os.environ.copy();inherited.update(env)
        checked=subprocess.run(['bash','-c','source "$1"; printf "%s\\n%s\\n" "$DB_IMAGE" "$ORDS_IMAGE"','image-boundary',str(source)],env=inherited,capture_output=True,text=True,check=True)
        assert checked.stdout.splitlines()==[lab.DB_IMAGE,lab.ORDS_CATALOG['26.1'][1]]
    verifier = (ROOT / 'scripts/apex-db-verify.sql').read_text()
    assert "'&1'" in verifier and 'l_owner' in verifier and 'APEX_240200' not in verifier
    no_workspace = dict(active=True, workspace=False)
    require_workspace = lab.parser().parse_args(['verify','--workspace'])
    with patch.object(lab,'credential_env') as native:
        refuses(lambda:lab.verify(require_workspace,no_workspace));native.assert_not_called()
    # Run the actual shell wrapper, intercepting only its delegated Python checker.
    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp); stub = temp/'python3'; calls = temp/'calls'
        stub.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$E31_WRAPPER_CALLS"\n'); stub.chmod(0o700)
        env = os.environ | {'PATH': str(temp)+os.pathsep+os.environ['PATH'], 'APEX_TRAINING_TARGET': str(temp/'synthetic-target.json'), 'E31_WRAPPER_CALLS': str(calls)}
        check = subprocess.run(['bash', 'docs/training/scripts/setup-apex-lab.sh', '--check'], cwd=ROOT, env=env, capture_output=True)
        assert check.returncode == 0 and calls.read_text().strip() == 'docs/training/scripts/existing_target.py'
        calls.unlink()
        install = subprocess.run(['bash', 'docs/training/scripts/setup-apex-lab.sh', '--install'], cwd=ROOT, env=env, capture_output=True)
        assert install.returncode != 0 and not calls.exists()
        # Client-only setup is allowed even with an external target selected.
        # Intercept checks/downloads/extraction, not the actual wrapper dispatch.
        fixture_root=temp/'empty-checkout';fixture_root.mkdir()
        for name,body in {
          'git':'printf "%s\\n" "$E31_EMPTY_CHECKOUT"',
          'uname':'[ "$1" = -s ] && echo Darwin || echo arm64',
          'shasum':'cat >/dev/null; echo synthetic-checksum-OK',
          'curl':'while [ "$#" -gt 0 ]; do if [ "$1" = -o ]; then shift; printf synthetic-archive > "$1"; fi; shift; done',
          'tar':'mkdir -p .local-apex/tools/jdk-21.0.12.1+1/Contents/Home/bin; touch .local-apex/tools/jdk-21.0.12.1+1/Contents/Home/bin/java; chmod u+x .local-apex/tools/jdk-21.0.12.1+1/Contents/Home/bin/java',
          'unzip':'mkdir -p .local-apex/tools/sqlcl-25.4.1.022.0618/sqlcl/bin; touch .local-apex/tools/sqlcl-25.4.1.022.0618/sqlcl/bin/sql',
          'podman':'echo unexpected-podman >&2; exit 96'}.items():
            executable=temp/name;executable.write_text('#!/bin/sh\n'+body+'\n');executable.chmod(0o700)
        env['E31_EMPTY_CHECKOUT']=str(fixture_root)
        clients=subprocess.run(['bash','docs/training/scripts/setup-apex-lab.sh','--tools'],cwd=ROOT,env=env,capture_output=True)
        assert clients.returncode==0 and b'From this checkout' in clients.stdout and not calls.exists(),clients.stderr
        assert (fixture_root/'.local-apex/tools/java21.tar.gz').exists() and (fixture_root/'.local-apex/tools/sqlcl-25.4.1.022.0618/sqlcl/bin/sql').exists()
        (temp/'git').unlink()
        env.pop('APEX_TRAINING_TARGET')
        rebuild = subprocess.run(['bash', 'docs/training/scripts/setup-apex-lab.sh', '--rebuild'], cwd=ROOT, env=env, capture_output=True)
        assert rebuild.returncode != 0 and not calls.exists() and b'retired' in rebuild.stderr
    for existing in (True, False):
        fake = type('Engine', (), {'connection':'apex-cicd', 'run':lambda self,*a,**kw: subprocess.CompletedProcess(a, 0 if a == ('info',) and not kw else 1, '', '')})()
        with patch.object(lab.sys, 'platform', 'darwin'), patch.object(lab.subprocess, 'run', side_effect=[subprocess.CompletedProcess([],0,'apex-cicd' if existing else '', ''), subprocess.CompletedProcess([],0,'','')]) as run:
            lab.ensure_engine(fake)
            assert run.call_args_list[1].args[0][2] == ('start' if existing else 'init')
    capacity_and_diagnostics()
    print('UT-1 PASS: selection, early refusal, version expectations, capacity and native failure diagnostics')


def capacity_and_diagnostics():
    gib = 1024**3
    native = type('CapacityEngine', (), {'connection': 'apex-cicd', 'run': lambda self, *a, **k:
        subprocess.CompletedProcess(a, 0, json.dumps({'host': {'cpus': 4}, 'store': {'graphRoot': '/native/storage'}}), '')})()
    selected = {('container', 'owned-db'): {'State': {'Running': True, 'CgroupPath': '/owned'}},
                ('volume', 'owned-data'): {'Mountpoint': '/native/owned-data'}}
    evidence = {'available': 2*gib, 'free_disk': 20*gib, 'anon': 4*gib, 'shmem': 0}
    def read_vm(_native, command):
        if command == 'cat /proc/meminfo':
            return f"MemTotal: {12*gib//1024} kB\nMemAvailable: {evidence['available']//1024} kB\n"
        if command.startswith('df '): return f"Filesystem 1024-blocks Used Available Capacity Mounted on\n/dev/vda 99999999 0 {evidence['free_disk']//1024} 0% /var\n"
        if 'memory.stat' in command: return f"anon {evidence['anon']}\nshmem {evidence['shmem']}\nfile {100*gib}\n"
        if command.startswith('sudo -n du '): return '1024 /native/owned-data\n'
        raise AssertionError(command)
    with patch.object(lab, 'machine_read', side_effect=read_vm), patch.object(lab.shutil, 'disk_usage', return_value=type('Disk', (), {'free': 20*gib})()), contextlib.redirect_stdout(io.StringIO()):
        refuses(lambda: lab.capacity_preflight(native, {}))  # preservation cannot credit retained workloads
        lab.capacity_preflight(native, selected)  # default replacement credits only selected anonymous/shared memory
        evidence['anon'] = 0
        refuses(lambda: lab.capacity_preflight(native, selected))  # available file cache is not counted twice
        evidence['available'] = 6*gib
        lab.capacity_preflight(native, {})
        evidence['free_disk'] = gib
        refuses(lambda: lab.capacity_preflight(native, {}))
    args = lab.parser().parse_args(['init'])
    identity = 'a'*64
    target = lab.names(args.lab, args.stack)['container'][1]+'-install'
    events = type('EventEngine', (), {'connection': 'apex-cicd', 'run': lambda self, *a, **k:
        subprocess.CompletedProcess(a, 0, identity+'|'+target+'|died|137\n', '')})()
    with patch.object(lab, 'machine_read', return_value='oom-kill: task_memcg=/libpod-'+identity+'.scope/container,task=java'):
        assert 'VM OUT OF MEMORY' in lab.install_failure(events, args, 'ords-install', 137, '2026-12-13T07:56:39+00:00')
    with patch.object(lab, 'machine_read', return_value='oom-kill: task_memcg=/libpod-'+('b'*64)+'.scope/container,task=java'):
        message = lab.install_failure(events, args, 'ords-install', 137, '2026-12-13T07:56:39+00:00')
        assert 'VM OUT OF MEMORY' not in message and 'not confirmed' in message and 'stage=ords-install exit=137' in message


def cache_tests():
    with tempfile.TemporaryDirectory() as temp:
        home = Path(temp).resolve()
        with patch.object(lab.Path, 'home', return_value=home):
            old_umask=os.umask(0o022)
            try:
                engine=type('Info',(),{'run':lambda self,*a,**k:subprocess.CompletedProcess(a,0,json.dumps({'host':{'hostname':'fresh'},'store':{'graphRoot':'/synthetic'}}),'')})()
                first=lab.lifecycle_state(engine,'foundation')
                with first.lock():pass
                default_cache=lab.Cache(home/'.config/apex-cicd/passwords.json')
                with default_cache.lock():default_cache.write(default_cache.read())
                assert default_cache.path.parent.stat().st_mode & 0o777==0o700
                with first.lock(),default_cache.lock():pass
            finally:os.umask(old_umask)
            c = lab.Cache(home / 'private/passwords.json')
            record = dict(active=True, database_version='23.26.3', apex_version='24.2', ords_version='25.3.0', db_port=1521, http_port=8080, workspace=True, passwords={k: 'Synthetic_TEST_123456' for k in lab.PASSWORD_KEYS})
            with c.lock():
                d = c.read(); d['stacks']['engine/lab/alpha'] = record; c.write(d)
            assert c.path.stat().st_mode & 0o777 == 0o600 and c.path.parent.stat().st_mode & 0o777 == 0o700
            with c.lock():
                d = c.read(); d['stacks']['engine/lab/alpha']['passwords']['ORACLE_PASSWORD'] = 'Synthetic_UPDATED_123456'; c.write(d)
            assert c.read()['stacks']['engine/lab/alpha']['passwords']['ORACLE_PASSWORD'] == 'Synthetic_UPDATED_123456'
            assert c.read()['stacks']['engine/lab/alpha']['passwords']['SYS_PASSWORD'] == 'Synthetic_TEST_123456'
            assert c.read()['stacks']['engine/lab/alpha']['passwords']['APEX_REST_PUBLIC_USER_PASSWORD'] == 'Synthetic_TEST_123456'
            with c.lock():
                d=c.read(); d['stacks']['engine/lab/alpha']['passwords']['ORDS_PASSWORD']='Listener_CHANGED_123'; c.write(d)
            assert c.read()['stacks']['engine/lab/alpha']['passwords']['ORDS_PUBLIC_USER_PASSWORD']=='Synthetic_TEST_123456'
            c.path.chmod(0o644); refuses(c.read); c.path.chmod(0o600)
            link = home / 'link'; link.symlink_to(c.path); refuses(lambda: lab.Cache(link))
            outside = home / '../escaped.json'; refuses(lambda: lab.Cache(outside))
            checkout = home / 'checkout'; checkout.mkdir(); (checkout / '.git').mkdir(); refuses(lambda: lab.Cache(checkout / 'cache.json'))
            for damaged in ('account','port','active'):
                broken=json.loads(json.dumps({'version':1,'stacks':{'engine/lab/alpha':record}}))
                bad=broken['stacks']['engine/lab/alpha']
                if damaged=='account':bad['passwords'].pop('LAB_USER')
                elif damaged=='port':bad['db_port']='1521'
                else:bad.pop('active')
                c.write(broken);refuses(c.read)
            c.path.write_text('{'); refuses(c.read)
            c.path.write_text(json.dumps({'version': 1, 'stacks': {}}))
            # A second descriptor cannot take the held lifecycle/cache lock.
            with c.lock():
                fd = os.open(c.path.with_suffix('.lock'), os.O_RDWR)
                try:
                    try: lab.fcntl.flock(fd, lab.fcntl.LOCK_EX | lab.fcntl.LOCK_NB)
                    except BlockingIOError: pass
                    else: raise AssertionError('Lock did not exclude a second owner')
                finally: os.close(fd)
    # Manual credentials are data at the shell boundary, including metacharacters.
    literal = "Synthetic_'$()&;`literal` Ω"
    lab.safe_password(literal,'APEX_ADMIN_PASSWORD');lab.safe_password("short$&'()",'ORACLE_PASSWORD')
    refuses(lambda:lab.safe_password('line\nbreak','APEX_ADMIN_PASSWORD'))
    args=lab.parser().parse_args(['init'])
    passwords={k:'Synthetic_TEST_123456' for k in lab.PASSWORD_KEYS};passwords['APEX_ADMIN_PASSWORD']=literal
    with lab.credential_env(args,{'passwords':passwords}) as environment:
        checked=subprocess.run(['bash','-c','source "$APEX_CREDENTIALS_FILE"; printf "%s" "$APEX_ADMIN_PASSWORD"'],env=environment,capture_output=True,text=True,check=True)
        assert checked.stdout==literal and not checked.stderr
    secret = 'Synthetic_SECRET_123456'
    failed = subprocess.CompletedProcess([], 1, 'rejected ' + secret, '')
    with patch.object(lab.subprocess, 'run', return_value=failed):
        try: lab.private_run(['native'], {'test': secret})
        except RuntimeError as err: assert secret not in str(err) and 'omitted' in str(err)
        else: raise AssertionError('Failed private command was accepted')
    # Native verification consumes private results before exposing an allowlist.
    for private_values,output,status,expected,error in [
        ({'x':"Hidden_'quote"},"select 'Hidden_''quote' from dual;\nORA-01017: private diagnostic\n",1,(),True),
        ({'x':'SyntheticPrefix','y':'SyntheticPrefixDistinctSuffix'},'SyntheticPrefixDistinctSuffix\n',1,(),True),
        ({'x':'PRIVATE_ADMIN_OK'},'PRIVATE_ADMIN_OK\n',0,('PRIVATE_ADMIN_OK',),False),
        ({'x':'ORA'},'ORA-01017: private diagnostic\n',0,(),True)]:
        response=subprocess.CompletedProcess([],status,output,'')
        with patch.object(lab.subprocess,'run',return_value=response):
            try:result=lab.private_run(['native'],private_values,expected_lines=expected)
            except RuntimeError as err:
                assert error and 'private diagnostic' not in str(err) and "Hidden_''quote" not in str(err) and 'DistinctSuffix' not in str(err)
                if 'ORA-01017' in output:assert 'ORA-01017' in str(err)
            else:assert not error and 'PRIVATE_ADMIN_OK' in result
    # Checkpoint four-field active/historical caches migrate without blocking recovery.
    with tempfile.TemporaryDirectory() as temp:
        home=Path(temp).resolve()
        with patch.object(lab.Path,'home',return_value=home):
            c=lab.Cache(home/'private/passwords.json')
            base_record=dict(active=True,database_version='23.26.3',apex_version='24.2',ords_version='25.3.0',db_port=1521,http_port=8080,workspace=True,passwords={k:'Synthetic_TEST_123456' for k in ('ORACLE_PASSWORD','APEX_ADMIN_PASSWORD','ORDS_PASSWORD','LAB_USER')})
            historical=copy.deepcopy(base_record);historical['active']=False;historical['workspace']=False
            with c.lock():c.write({'version':1,'stacks':{'apex-cicd/foundation/default':base_record,'apex-cicd/foundation/old':historical}})
            with c.lock():
                d=c.read();assert c.needs_migration
                assert d['stacks']['apex-cicd/foundation/default']['passwords']['SYS_PASSWORD']=='Synthetic_TEST_123456'
                assert 'LAB_USER' not in d['stacks']['apex-cicd/foundation/old']['passwords'] and d['stacks']['apex-cicd/foundation/old']['unprovisioned_defaults']['LAB_USER']=='Synthetic_TEST_123456'
                c.write(d)
            with patch.object(lab.sys,'stdin',io.StringIO('New$special_value\n')),contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
                lab.main(['password','--cache',str(c.path),'update','ORACLE_PASSWORD','--stdin'])
            updated=c.read()['stacks']['apex-cicd/foundation/default']['passwords']
            assert updated['ORACLE_PASSWORD']=='New$special_value' and updated['SYS_PASSWORD']=='Synthetic_TEST_123456'
            with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
                refuses(lambda:lab.main(['password','--cache',str(c.path),'--stack','old','get','LAB_USER']))
    # The five/six-field checkpoint layouts migrate runtime defaults separately.
    with tempfile.TemporaryDirectory() as temp:
        home=Path(temp).resolve()
        with patch.object(lab.Path,'home',return_value=home):
            c=lab.Cache(home/'private/passwords.json')
            old=dict(active=True,database_version='23.26.3',apex_version='26.1',ords_version='26.1.1',db_port=1522,http_port=8081,workspace=True,passwords={k:'Synthetic_RUNTIME_123' for k in lab.PASSWORD_KEYS if k!='ORDS_PUBLIC_USER_PASSWORD'})
            historical=copy.deepcopy(old);historical.update(active=False,workspace=False);historical['passwords'].pop('LAB_USER')
            with c.lock():c.write({'version':1,'stacks':{'apex-cicd/foundation/default':old,'apex-cicd/foundation/old':historical}})
            with c.lock():
                d=c.read();assert c.needs_migration
                for r in d['stacks'].values():
                    assert r['passwords']['ORDS_PUBLIC_USER_PASSWORD']=='Synthetic_RUNTIME_123'
                    assert 'earlier manual rotation' in r['account_migration']
                c.write(d)
            with patch.object(lab.sys,'stdin',io.StringIO('Listener$changed\n')),contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
                lab.main(['password','--cache',str(c.path),'update','ORDS_PASSWORD','--stdin'])
            got=c.read()['stacks']['apex-cicd/foundation/default']['passwords']
            assert got['ORDS_PASSWORD']=='Listener$changed' and got['ORDS_PUBLIC_USER_PASSWORD']=='Synthetic_RUNTIME_123'
    # Distinct private cache paths still share the canonical engine/lab lock.
    with tempfile.TemporaryDirectory() as temp:
        home = Path(temp).resolve()
        engine = type('Info', (), {'run':lambda self,*a,**kw: subprocess.CompletedProcess(a,0,json.dumps({'host':{'hostname':'e31-unit-engine'},'store':{'graphRoot':'/synthetic/store'}}),'')})()
        with patch.object(lab.Path,'home',return_value=home):
            state = lab.lifecycle_state(engine,'lab')
            code = '''import importlib.util,subprocess,json,os
from pathlib import Path
s=importlib.util.spec_from_file_location('lab',os.environ['E31_MODULE']);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
e=type('Info',(),{'run':lambda self,*a,**k:subprocess.CompletedProcess(a,0,json.dumps({'host':{'hostname':'e31-unit-engine'},'store':{'graphRoot':'/synthetic/store'}}),'')})()
state=m.lifecycle_state(e,'lab');Path(os.environ['E31_READY']).write_text('attempting')
with state.lock():
 with m.Cache(Path.home()/'cache-b/passwords.json').lock(): Path(os.environ['E31_ENTERED']).write_text('entered inventory/mutation boundary')
'''
            ready=home/'ready';entered=home/'entered'
            with state.lock(), lab.Cache(home/'cache-a/passwords.json').lock():
                env=os.environ|{'HOME':str(home),'E31_MODULE':str(ROOT/'scripts/apex-lab.py'),'E31_READY':str(ready),'E31_ENTERED':str(entered)}
                child=subprocess.Popen([sys.executable,'-c',code],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
                deadline=time.monotonic()+10
                while not ready.exists() and child.poll() is None and time.monotonic()<deadline: time.sleep(.02)
                assert ready.exists();time.sleep(.1);assert child.poll() is None and not entered.exists()
            output,error=child.communicate(timeout=10)
            assert child.returncode==0 and entered.exists(),error
    print('UT-2 PASS: home path, permissions, atomic update, symlink/Git/malformed refusal, lock exclusion, redaction')


def ownership():
    # Native force-removal is limited to the exact selected ID after stop failure.
    broken = FakePodman(fixture())
    original_run = broken.run
    def failed_stop(*args, **kwargs):
        if args[0] == 'stop':
            broken.mutations.append(args)
            return subprocess.CompletedProcess(args, 125, '', 'network not found')
        return original_run(*args, **kwargs)
    broken.run = failed_stop
    owned = broken.objects.copy()
    with contextlib.redirect_stdout(io.StringIO()): lab.apply_cleanup(broken, owned)
    assert not broken.objects
    forced = [a for a in broken.mutations if a[:3] == ('container', 'rm', '--force')]
    assert len(forced) == 2 and all(a[-1].startswith('synthetic-e31test-alpha-') for a in forced)
    # A missing original ORDS container must not hide a surviving owned DB.
    partial = fixture('foundation', 'default', labelled=False)
    del partial['container', 'apex-ords']
    engine = FakePodman(partial)
    chosen, _ = lab.cleanup_plan(engine, 'foundation')
    assert set(chosen) == set(partial) and not engine.mutations
    expected = {(kind, name) for kind, ns in lab.names('foundation', 'default').items() for name in ns}
    removal = FakePodman(partial)
    output = io.StringIO()
    with contextlib.redirect_stdout(output): lab.apply_cleanup(removal, chosen, expected=expected)
    assert 'ALREADY ABSENT container apex-ords' in output.getvalue()
    assert 'DELETED container apex-db' in output.getvalue() and not removal.objects
    # A separate preserved target does not inspect that unrelated default topology.
    chosen, _ = lab.cleanup_plan(engine, 'foundation', {'another'}, removal=False)
    assert not chosen and not engine.mutations
    # Matching names alone still cannot authorize deleting unlabelled orphan data.
    orphans = {k: v for k, v in partial.items() if k[0] != 'container'}
    refuses(lambda: lab.cleanup_plan(FakePodman(orphans), 'foundation'))
    foreign = copy.deepcopy(partial)
    foreign['container', 'apex-db']['ImageName'] = 'foreign-image'
    refuses(lambda: lab.cleanup_plan(FakePodman(foreign), 'foundation'))
    # Explicit selected overwrite leaves the original default byte-for-byte intact.
    selected_stack = fixture('foundation', 'another')
    engine = FakePodman(partial | selected_stack)
    chosen, _ = lab.cleanup_plan(engine, 'foundation', {'another'}, shared_networks={})
    assert set(chosen) == set(selected_stack)
    with contextlib.redirect_stdout(io.StringIO()): lab.apply_cleanup(engine, chosen)
    assert engine.objects == partial
    alpha = fixture(); beta = fixture(stack='beta'); unrelated = fixture('otherlab', 'unrelated')
    p = FakePodman(alpha | beta | unrelated)
    selected, _ = lab.cleanup_plan(p, 'e31test', {'beta'})
    assert set(selected) == set(beta) and not p.mutations
    with contextlib.redirect_stdout(io.StringIO()): lab.apply_cleanup(p, selected)
    assert p.objects == alpha | unrelated
    selected, _ = lab.cleanup_plan(p, 'e31test')
    with contextlib.redirect_stdout(io.StringIO()): lab.apply_cleanup(p, selected)
    assert p.objects == unrelated
    # An unlabelled canonical object is never authority to delete it.
    p = FakePodman({('volume', 'apex-data'): {'Labels': {}}})
    refuses(lambda: lab.cleanup_plan(p, 'foundation')); assert p.mutations == []
    p = FakePodman(fixture('foundation', 'default', labelled=False))
    chosen, _ = lab.cleanup_plan(p, 'foundation'); assert len(chosen) == 7 and not p.mutations
    foreign = fixture(); foreign['volume', 'wrong-name'] = foreign.pop(('volume', 'e31test-alpha-data'))
    p = FakePodman(foreign); refuses(lambda: lab.cleanup_plan(p, 'e31test')); assert not p.mutations
    # Untargeted resource consumers stop the complete plan before any mutation.
    shared = fixture() | {('container', 'unrelated'): {'Config': {}, 'Mounts': [{'Name': 'e31test-alpha-data'}], 'NetworkSettings': {'Networks': {}}}}
    p = FakePodman(shared); refuses(lambda: lab.cleanup_plan(p, 'e31test')); assert not p.mutations
    shared['container', 'unrelated']['Mounts'] = []; shared['container', 'unrelated']['NetworkSettings']['Networks'] = {'e31test-alpha-net': {}}
    p = FakePodman(shared); refuses(lambda: lab.cleanup_plan(p, 'e31test')); assert not p.mutations
    # Default replacement keeps only the shared network, not the owned DB/data.
    p = FakePodman(shared); retained = {}
    chosen, stacks = lab.cleanup_plan(p, 'e31test', shared_networks=retained)
    assert ('network', 'e31test-alpha-net') not in chosen
    assert ('volume', 'e31test-alpha-data') in chosen and ('container', 'e31test-alpha-db') in chosen
    assert retained['e31test-alpha-net']['identity'] == lab.native_identity('network', shared['network', 'e31test-alpha-net'])
    assert not p.mutations
    with contextlib.redirect_stdout(io.StringIO()): lab.apply_cleanup(p, chosen)
    assert set(p.objects) == {('network', 'e31test-alpha-net'), ('container', 'unrelated')}
    # An interrupted legacy replacement can recognize its kept network alone.
    legacy = fixture('foundation', 'default', labelled=False)
    network = legacy['network', 'apex-net']
    remembered = {'apex-net': {'stack': 'default', 'identity': lab.native_identity('network', network)}}
    p = FakePodman({('network', 'apex-net'): network})
    objects, _ = lab.cleanup_plan(p, 'foundation', removal=False, retained_networks=remembered)
    assert set(objects) == {('network', 'apex-net')}
    objects, _ = lab.cleanup_plan(p, 'foundation', {'different'}, removal=False, retained_networks=remembered)
    assert not objects
    p.objects['network', 'apex-net']['Id'] = 'replacement'
    refuses(lambda: lab.cleanup_plan(p, 'foundation', retained_networks=remembered))
    p = FakePodman(fixture())
    def fail(*args, **kw): p.mutations.append(args); raise RuntimeError('Native refusal')
    p.run = fail
    with contextlib.redirect_stdout(io.StringIO()): refuses(lambda: lab.apply_cleanup(p, p.objects))
    assert len(p.mutations) == 1
    for discrepancy in ('owner', 'bind'):
        legacy = fixture('foundation', 'default', labelled=False)
        if discrepancy == 'owner': legacy['volume', 'apex-data']['Labels']['owner'] = 'foreign'
        else: legacy['container', 'apex-db']['Mounts'].append(dict(Type='bind', Source='/foreign', Destination='/foreign'))
        p = FakePodman(legacy); refuses(lambda: lab.cleanup_plan(p, 'foundation')); assert not p.mutations
    # Inventory ignores deletion-only consumers, while removal refuses them.
    p = FakePodman(shared); inspected, _ = lab.cleanup_plan(p, 'e31test', removal=False)
    assert len(inspected) == 7 and not p.mutations
    # Identity receipt resumes a partial native cleanup but refuses a replacement.
    objects = fixture('foundation', 'default', labelled=False)
    receipt = {k+'/'+n: {'identity':lab.native_identity(k,o), 'stack':'default'} for (k,n),o in objects.items()}
    del objects['container','apex-ords']
    mismatch=FakePodman(objects)
    refuses(lambda:lab.cleanup_plan(mismatch,'foundation',{'unrelated'},receipt=receipt))
    assert not mismatch.mutations and len(mismatch.objects)==6
    p = FakePodman(objects); pending, _ = lab.cleanup_plan(p, 'foundation', receipt=receipt)
    assert len(pending) == 6 and not p.mutations
    p.objects['volume','apex-data']['CreatedAt'] = 'replacement'
    refuses(lambda: lab.cleanup_plan(p, 'foundation', receipt=receipt)); assert not p.mutations
    # A replacement hidden by changed labels must still be inspected by receipt name.
    objects=fixture();receipt={k+'/'+n:{'identity':lab.native_identity(k,o),'stack':'alpha'} for (k,n),o in objects.items()}
    del objects['container','e31test-alpha-ords']
    replacement=objects['volume','e31test-alpha-data'];replacement['CreatedAt']='new-foreign-identity';replacement['Labels']={'owner':'foreign'}
    hidden=FakePodman(objects);saved=copy.deepcopy(receipt)
    refuses(lambda:lab.cleanup_plan(hidden,'e31test',receipt=receipt))
    assert not hidden.mutations and receipt==saved and hidden.objects==objects
    # Inject a real planner/executor interruption after one successful removal.
    p=FakePodman(fixture('foundation','default',labelled=False)); initial=copy.deepcopy(p.objects)
    receipt={k+'/'+n:{'identity':lab.native_identity(k,o),'stack':'default'} for (k,n),o in initial.items()}
    original=p.run
    def interrupted(*a,**kw):
        if a[0]=='stop' and a[-1]=='apex-db': raise RuntimeError('injected stop interruption after ORDS removal')
        return original(*a,**kw)
    p.run=interrupted
    with contextlib.redirect_stdout(io.StringIO()): refuses(lambda:lab.apply_cleanup(p,initial))
    assert ('container','apex-ords') not in p.objects and ('container','apex-db') in p.objects
    p.run=original; resumed,stacks=lab.cleanup_plan(p,'foundation',receipt=receipt)
    with contextlib.redirect_stdout(io.StringIO()):lab.apply_cleanup(p,resumed)
    assert not p.objects
    # Bookkeeping preserves passwords while deactivating only removed stack records.
    a=lab.parser().parse_args(['cleanup','--lab','e31test','--all'])
    data={'stacks':{'apex-cicd/e31test/alpha':{'active':True},'apex-cicd/e31test/beta':{'active':True}}}
    lab.deactivate(data,a,{'alpha'});assert not data['stacks']['apex-cicd/e31test/alpha']['active'] and data['stacks']['apex-cicd/e31test/beta']['active']
    fake_state=type('State',(),{'write':lambda self,value: (_ for _ in ()).throw(AssertionError('dry-run wrote state'))})()
    p=FakePodman(fixture());chosen,stacks=lab.cleanup_plan(p,'e31test')
    with contextlib.redirect_stdout(io.StringIO()):lab.cleanup_with_receipt(p,fake_state,{},chosen,stacks,True)
    assert not p.mutations
    # Command-path recovery retains the full receipt until cache bookkeeping commits.
    with tempfile.TemporaryDirectory() as temp:
        home=Path(temp).resolve()
        with patch.object(lab.Path,'home',return_value=home):
            c=lab.Cache(home/'private/passwords.json');state=lab.Cache(home/'canonical/state.json')
            full=dict(active=True,database_version='23.26.3',apex_version='24.2',ords_version='25.3.0',db_port=1521,http_port=8080,workspace=True,passwords={k:'Synthetic_TEST_123456' for k in lab.PASSWORD_KEYS})
            with c.lock():c.write({'version':1,'stacks':{'apex-cicd/foundation/default':full}})
            p=FakePodman(fixture('foundation','default',labelled=False));native_run=p.run
            def invoke(*a,**kw):
                if a and a[0]=='info':return subprocess.CompletedProcess(a,0,'{}','')
                return native_run(*a,**kw)
            p.run=invoke
            original_write=lab.Cache.write
            def failing_write(self,value):
                if self.path==c.path:raise OSError('injected credential-cache write failure')
                return original_write(self,value)
            argv=['cleanup','--all','--cache',str(c.path)]
            with patch.object(lab,'Podman',return_value=p),patch.object(lab,'lifecycle_state',return_value=state),patch.object(lab.Cache,'write',failing_write),contextlib.redirect_stdout(io.StringIO()):
                try:lab.main(argv)
                except OSError:pass
                else:raise AssertionError('Expected injected write failure')
            assert not p.objects and state.read().get('cleanup_receipt') and c.read()['stacks']['apex-cicd/foundation/default']['active']
            before=state.path.read_text();calls=len(p.mutations)
            with patch.object(lab,'Podman',return_value=p),patch.object(lab,'lifecycle_state',return_value=state),contextlib.redirect_stdout(io.StringIO()):
                refuses(lambda:lab.main(['cleanup','--stack','other','--cache',str(c.path)]))
                assert state.path.read_text()==before and len(p.mutations)==calls
                lab.main(argv)
            assert not state.read().get('cleanup_receipt') and not c.read()['stacks']['apex-cicd/foundation/default']['active']
    print('UT-3 PASS: selected/all isolation, legacy recognition/refusal, foreign collision, consumer guard and failure stop')


if __name__ == '__main__':
    {'selection': selection, 'cache': cache_tests, 'ownership': ownership}[sys.argv[1]]()
