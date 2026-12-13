#!/usr/bin/env python3
"""Native Foundation tool selection and read-only lesson readiness on macOS."""
import argparse
import datetime as dt
import hashlib
import html
import importlib.util
import json
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import urllib.parse
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = Path.home() / '.config/apex-cicd/foundation.json'
FORMULAE = {'bash':'bash', 'git':'git', 'gh':'gh', 'python':'python', 'java':'openjdk', 'podman':'podman', 'sqlcl':'sqlcl'}
EXE = {'python':'python3', 'java':'java', 'sqlcl':'sql'}
QUALIFIED = {'25.4.1.0':'25.4.1.022.0618', '25.4.2.0':'25.4.2.37.1654'}
JAVA_BUILD = '21.0.12.1+1'
VENDOR_SQL = ('https://download.oracle.com/otn_software/java/sqldeveloper/sqlcl-25.4.1.022.0618.zip', 'b717d83aa1a7ada2ca38e7c8be5b369ea6a2f9f50c5fdb55e18d263b471ecab9')
VENDOR_JAVA = ('https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.12.1%2B1/OpenJDK21U-jdk_aarch64_mac_hotspot_21.0.12.1_1.tar.gz', '3623232f33a9c3baadf304480b2535f9a3cba8a58d42ecbb438ba267315d9998')

def require(value, message):
    if not value:
        raise ValueError(message)


def private_path(value, existing=False):
    p = Path(os.path.abspath(os.path.expanduser(str(value))))
    require(p.is_relative_to(Path.home().resolve()), 'Private configuration must be under your home directory.')
    for q in (p, *p.parents):
        require(not q.is_symlink(), 'Private path must not use symlinks.')
        require(not (q / '.git').exists(), 'Private configuration must be outside Git checkouts and scratch.')
    if existing or p.exists():
        s = p.stat()
        require(stat.S_ISREG(s.st_mode) and s.st_uid == os.getuid() and stat.S_IMODE(s.st_mode) == 0o600 and s.st_nlink == 1,
                'Private file must be user-owned, single-link and mode 0600.')
    return p


def save_private(p, data):
    p = private_path(p)
    p.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix='.foundation-', dir=p.parent)
    try:
        with os.fdopen(fd, 'w') as f:
            json.dump(data, f, indent=2); f.write('\n')
        os.replace(temp, p)
    finally:
        if os.path.exists(temp): os.unlink(temp)


def load_config(path):
    p = private_path(path)
    if not p.exists(): return {'version':1, 'tools':{}}
    d = json.loads(p.read_text())
    require(isinstance(d, dict) and d.get('version') == 1 and isinstance(d.get('tools'), dict), 'Invalid Foundation configuration; preserve and correct it privately.')
    require(set(d) <= {'version','tools'}, 'Unknown configuration fields; credentials belong in a separate private file.')
    for k, v in d['tools'].items():
        require(k in FORMULAE and isinstance(v, dict) and set(v) <= {'path','requested','resolved','source'}, 'Invalid tool selection.')
        require(isinstance(v.get('path'), str) and Path(v['path']).is_absolute(), 'Selected tool needs an absolute executable path.')
    return d


def invoke(argv, env=None, timeout=40, cwd=None):
    return subprocess.run(list(map(str, argv)), env=env, cwd=cwd, text=True, capture_output=True, timeout=timeout)


def runtime_env(tools):
    env = os.environ.copy()
    for k in ('JAVA_TOOL_OPTIONS','JDK_JAVA_OPTIONS','_JAVA_OPTIONS','SQLPATH'):
        env.pop(k, None)
    java = tools.get('java', {}).get('path')
    if java: env['JAVA_HOME'] = str(Path(java).resolve().parent.parent)
    paths = [str(Path(v['path']).parent) for v in tools.values() if v.get('path')]
    env['PATH'] = os.pathsep.join(dict.fromkeys(paths + env.get('PATH','/usr/bin:/bin').split(os.pathsep)))
    env['GIT_TERMINAL_PROMPT'] = '0'; env['GCM_INTERACTIVE'] = 'never'; env['GH_PROMPT_DISABLED'] = '1'
    return env


def validate_handoff(tools, env=None):
    env = env or runtime_env(tools)
    for name, selection in tools.items():
        selected = selection['path']
        require(Path(selected).is_file() and os.access(selected,os.X_OK), 'Selected '+name+' executable is stale or unavailable. Rerun explicit setup/--use before exporting the environment.')
        actual = shutil.which(EXE.get(name,name),path=env['PATH'])
        require(actual and os.path.samefile(actual,selected), 'PATH cannot represent the selected '+name+' executable '+selected+'. It resolves a different command. Choose compatible bin directories, or use a separate tool configuration; no selection was substituted.')
    java = tools.get('java',{}).get('path')
    if java: require(os.path.samefile(Path(env['JAVA_HOME'])/'bin/java',java),'JAVA_HOME differs from the selected Java executable.')
    return env


def observe(name, path, env):
    require(Path(path).is_absolute() and Path(path).is_file() and os.access(path, os.X_OK), 'Executable unavailable; select an installed absolute path or run explicit setup.')
    flags = ['-noupdates','-version'] if name == 'sqlcl' else (['-version'] if name == 'java' else ['--version'])
    p = invoke([path, *flags], env)
    require(p.returncode == 0, 'Executable failed its native version query; inspect the selected tool and Java compatibility.')
    output = p.stdout + p.stderr
    patterns = {'sqlcl':r'Release\s+([0-9.]+)', 'java':r'version\s+"([^"\n]+)', 'bash':r'version\s+([0-9.]+)',
                'python':r'Python\s+([0-9.]+)', 'git':r'git version\s+([0-9.]+)', 'gh':r'gh version\s+([0-9.]+)', 'podman':r'podman version\s+([0-9.]+)'}
    m = re.search(patterns[name], output, re.I)
    require(m, 'Native version was not recognized; no compatibility claim is made.')
    build = re.search(r'Build:\s*([0-9.]+)', output, re.I) if name == 'sqlcl' else (re.search(r'build\s+([^\s)]+)', output, re.I) if name == 'java' else None)
    return {'version':m[1], 'build':build[1] if build else '', 'path':str(path), 'realpath':str(Path(path).resolve())}


def assignments(values, mode):
    result = {}
    for value in values:
        key, sep, v = value.partition('=')
        require(sep and key in FORMULAE and v and key not in result, 'Use each tool once as TOOL='+mode+'; tools: '+', '.join(FORMULAE))
        if mode == 'VERSION': require(v == 'latest-stable' or re.fullmatch(r'[0-9][0-9.+_-]*', v), 'Use a numeric version, latest-stable or --use TOOL=/absolute/path.')
        else: require(Path(v).is_absolute(), '--use requires an absolute executable path.')
        result[key] = v
    return result


def brew_path():
    p = shutil.which('brew') or next((p for p in ('/opt/homebrew/bin/brew','/usr/local/bin/brew') if Path(p).is_file()), None)
    require(p, 'Homebrew is absent. Follow https://brew.sh/ and its post-install shell instructions, then rerun explicit setup. No installer was run.')
    return p


def native_selection(name, version=None):
    brew = brew_path()
    if (name == 'java' and version == JAVA_BUILD) or (name == 'sqlcl' and version in QUALIFIED.values()):
        require(platform.machine() == 'arm64', 'This qualified vendor pin supports Apple Silicon macOS; retain a compatible existing executable on this host.')
        return {'tool':name, 'kind':'vendor', 'requested':version, 'resolved':version, 'source':'qualified Oracle/Temurin vendor distribution'}
    formula = FORMULAE[name]
    if version and name in ('java','python'):
        formula = ('openjdk@' if name == 'java' else 'python@') + (version.split('.')[0] if name == 'java' else '.'.join(version.split('.')[:2]))
    flag = '--cask' if name == 'sqlcl' else '--formula'
    p = invoke([brew,'info','--json=v2',flag,formula], timeout=60)
    require(p.returncode == 0, 'Requested native formula/version is unavailable. Use --use with your compatible installation or choose a version listed by brew info '+formula+'.')
    d = json.loads(p.stdout)['casks' if name == 'sqlcl' else 'formulae'][0]
    resolved = d['version'] if name == 'sqlcl' else d['versions']['stable']
    require(not version or version == resolved, 'Requested '+str(version)+' is unavailable; native '+formula+' resolves '+resolved+'. Select that exact release explicitly or use an existing compatible path; nothing was substituted.')
    return {'tool':name, 'kind':'brew', 'brew':brew, 'formula':d.get('name') if name != 'sqlcl' else 'sqlcl', 'flag':flag, 'requested':version or 'latest-stable', 'resolved':resolved, 'source':'Homebrew stable metadata'}


def vendor_install(name, version):
    base = private_path(Path.home()/'.local/share/apex-cicd/tools/anchor').parent
    base.mkdir(parents=True, mode=0o700, exist_ok=True)
    if name == 'sqlcl' and version == '25.4.2.37.1654':
        p = invoke(['/bin/bash', ROOT/'sprint-work/E.30/install-sqlcl.sh',base], timeout=900)
        require(p.returncode == 0, 'Qualified Oracle bundle installer failed. Inspect vendor availability and retry; no version substitution.')
        return p.stdout.strip().splitlines()[-1]
    target = base / (('sqlcl-' if name == 'sqlcl' else 'java-')+version)
    exe = target / ('sqlcl/bin/sql' if name == 'sqlcl' else 'jdk-21.0.12.1+1/Contents/Home/bin/java')
    if exe.is_file(): return str(exe)
    url, digest = VENDOR_SQL if name == 'sqlcl' else VENDOR_JAVA
    print('Downloading checksum-pinned vendor '+name+' '+version+' into private home data.',flush=True)
    with tempfile.TemporaryDirectory(prefix='.vendor-',dir=base) as temp:
        temp = Path(temp); archive = temp/'download'
        with urllib.request.urlopen(url,timeout=60) as source, archive.open('wb') as out:
            shutil.copyfileobj(source,out)
        with archive.open('rb') as f: actual = hashlib.file_digest(f,'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hashlib.sha256(f.read()).hexdigest()
        require(actual == digest, 'Vendor checksum mismatch; do not use this download. No installation selected.')
        extracted = temp/'extract';extracted.mkdir()
        if name == 'sqlcl':
            with zipfile.ZipFile(archive) as z:
                require(all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in z.namelist()), 'Unsafe vendor ZIP path.')
                z.extractall(extracted)
            (extracted/'sqlcl/bin/sql').chmod(0o755)
        else:
            with tarfile.open(archive) as t:
                require(all(not Path(m.name).is_absolute() and '..' not in Path(m.name).parts for m in t.getmembers()), 'Unsafe vendor TAR path.')
                for member in t.getmembers():
                    if member.issym() or member.islnk():
                        dest = (extracted/Path(member.name).parent/member.linkname) if member.issym() else (extracted/member.linkname)
                        require(dest.resolve().is_relative_to(extracted.resolve()), 'Vendor TAR link escapes extraction root.')
                if hasattr(tarfile,'data_filter'): t.extractall(extracted,filter='data')
                else: t.extractall(extracted)
        os.rename(extracted,target)
    require(exe.is_file(), 'Vendor archive layout differs; choose an existing compatible executable.')
    return str(exe)


def install(selection):
    name = selection['tool']
    if selection['kind'] == 'vendor': return vendor_install(name,selection['resolved'])
    brew, formula = selection['brew'], selection['formula']
    # Native Homebrew owns downloads, checksums and installation. No custom package lifecycle.
    p = subprocess.run([brew,'install',selection['flag'],formula], timeout=1800)
    require(p.returncode == 0, 'Native Homebrew installation failed (nonzero exit); exact cause is in the native output above. Inspect brew info/doctor, resolve the reported dependency/link issue or explicitly retain a verified compatible executable; no substitute was selected.')
    outdated = invoke([brew,'outdated','--json=v2',selection['flag'],formula], timeout=120)
    require(outdated.returncode == 0, 'Cannot confirm native package freshness; rerun brew info/outdated.')
    if json.loads(outdated.stdout).get('casks' if name == 'sqlcl' else 'formulae'):
        p = subprocess.run([brew,'upgrade',selection['flag'],formula], timeout=1800)
        require(p.returncode == 0, 'Native Homebrew upgrade failed; no alternate release selected.')
    p = invoke([brew,'--prefix'] if name == 'sqlcl' else [brew,'--prefix',formula])
    require(p.returncode == 0, 'Homebrew could not report the selected prefix.')
    prefix = Path(p.stdout.strip())
    exe = prefix/'bin'/EXE.get(name,name)
    if name == 'sqlcl': exe = (prefix/'bin/sqlcl').resolve()
    if name == 'java': exe = prefix/'libexec/openjdk.jdk/Contents/Home/bin/java'
    if name == 'python' and not exe.exists(): exe = prefix/'libexec/bin/python3'
    return str(exe)


def report_base(action, config, lesson=''):
    return {'schema':1, 'timestamp':dt.datetime.now(dt.timezone.utc).isoformat(), 'action':action, 'platform':platform.system()+' '+platform.machine(), 'lesson':lesson,
            'config':str(config), 'tools':{}, 'checks':[], 'next':['Rerun live readiness immediately before the dependent lesson operation; keep its native guards.'], 'target':None}


def add(report, stage, resource, status, observed, action='', **facts):
    report['checks'].append({'stage':stage, 'resource':resource, 'status':status, 'observed':str(observed), 'action':action, **facts})


def probe_tools(report, tools, needed):
    env = runtime_env({k:v for k,v in tools.items() if k in needed})
    for name in needed:
        selected = tools.get(name)
        try:
            require(selected, 'No selected executable. Run explicit setup or --use '+name+'=/absolute/path.')
            value = observe(name,selected['path'],env)
            report['tools'][name] = {**selected, **report['tools'].get(name,{}), **value}
            expected=report['tools'][name].get('resolved')
            actual=value['build'].removesuffix('-LTS') if name == 'sqlcl' or (name == 'java' and expected == JAVA_BUILD) else value['version']
            require(expected in (None,'existing','unavailable') or expected == actual, 'Resolved native version '+str(expected)+' differs from observed '+actual+'; refusing to save a silent substitution.')
            if name == 'python': require(tuple(map(int,value['version'].split('.')[:2])) >= (3,10), 'Python3.10+ required.')
            if name == 'git':
                p = invoke([selected['path'],'--list-cmds=main'],env)
                require(p.returncode == 0 and 'switch' in p.stdout.split(), 'Git with switch support is required.')
            add(report,'tools','executable '+name,'passed',value['path']+' — '+value['version']+(' build '+value['build'] if value['build'] else ''))
        except (ValueError,OSError,subprocess.SubprocessError) as e:
            if selected: report['tools'][name] = {'version':'unconfirmed','build':'', **selected, **report['tools'].get(name,{})}
            else: report['tools'].setdefault(name,{'requested':'not selected','resolved':'unavailable','path':'','version':'unconfirmed','build':''})
            add(report,'tools','executable '+name,'failed',str(e),'Select a compatible executable, then rerun. No automatic substitution.')
    return env


def project_build(project, git):
    require(project, 'Select --project with the Git checkout used for the native operation.')
    root = Path(project).resolve()
    p = invoke([git,'-C',root,'show','HEAD:.dbtools/project.config.json'])
    require(p.returncode == 0, 'Selected HEAD has no readable SQLcl project metadata; select the actual native project checkout.')
    meta = root/'.dbtools/project.config.json'
    require(meta.is_file() and meta.read_text() == p.stdout, 'SQLcl project metadata differs from selected HEAD; review/commit changes instead of bypassing compatibility.')
    version = json.loads(p.stdout)['sqlcl']['version']
    require(version in QUALIFIED, 'No qualified build recorded for source release '+str(version)+'. Request a reviewed toolchain qualification; never rewrite metadata to bypass it.')
    revision = invoke([git,'-C',root,'rev-parse','HEAD']).stdout.strip()
    return version, QUALIFIED[version], revision


def valid_oid(value):
    return isinstance(value,str) and re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})',value) is not None


def check_review(report, repositories, number, tools, env):
    if len(repositories) != 1 or not isinstance(number,int) or number < 1:
        add(report,'review','pull request selection','failed','Review requires one selected repository and --review-pr NUMBER.','Select the actual lesson PR; repository content access alone cannot prove PR/check visibility.');return
    repo = repositories[0].rpartition(':')[0]
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repo):return
    gh = tools.get('gh',{}).get('path')
    if not gh:
        add(report,'review','pull request '+repo+'#'+str(number),'blocked','GitHub CLI unavailable.','Select GitHub CLI and rerun.');return
    def read(path):
        result=invoke([gh,'api','--hostname','github.com','repos/'+repo+'/'+path],env)
        require(result.returncode == 0,'Selected PR/check API unavailable; permission/network cause unconfirmed.')
        return json.loads(result.stdout)
    head=None
    try:
        pr=read('pulls/'+str(number))
        require(isinstance(pr,dict) and pr.get('number') == number and isinstance(pr.get('head'),dict) and valid_oid(pr['head'].get('sha')),'Selected PR API identity/head is malformed or different.')
        head=pr['head']['sha']
        add(report,'review','pull request '+repo+'#'+str(number),'passed','Native API reads selected pull request metadata and head.')
    except (ValueError,OSError,subprocess.SubprocessError) as e:
        add(report,'review','pull request '+repo+'#'+str(number),'failed',str(e),'Grant required read-only pull-request access or correct the PR identity.')
    try:
        files=read('pulls/'+str(number)+'/files?per_page=1')
        require(isinstance(files,list) and all(isinstance(v,dict) and isinstance(v.get('filename'),str) for v in files),'Selected PR diff-file API response is malformed.')
        add(report,'review','pull request diff access','passed','Native API reads selected PR diff-file data; this is access qualification, not a complete diff review.')
    except (ValueError,OSError,subprocess.SubprocessError) as e:
        add(report,'review','pull request diff access','failed',str(e),'Confirm read-only pull-request permission before the lesson review.')
    if head is None:
        add(report,'review','pull request checks access','blocked','Selected PR head unconfirmed.','Correct PR metadata access first.');return
    try:
        checks=read('commits/'+head+'/check-runs?per_page=1')
        require(isinstance(checks,dict) and isinstance(checks.get('total_count'),int) and not isinstance(checks['total_count'],bool) and checks['total_count'] >= 0 and isinstance(checks.get('check_runs'),list),'Selected PR check-run API response is malformed.')
        add(report,'review','pull request checks access','passed','Native API reads check-run data for the selected PR head; no passing check conclusion is asserted.')
    except (ValueError,OSError,subprocess.SubprocessError) as e:
        add(report,'review','pull request checks access','failed',str(e),'Grant checks:read visibility; successful content access alone is insufficient.')


def check_repositories(report, repositories, operation, tools, env):
    require(repositories, 'Select the actual lesson repositories with --repo OWNER/REPO:read (sender/review) or :write (receiver publication).')
    if operation == 'publish': require(any(v.endswith(':write') for v in repositories), 'Publication requires an explicit receiver :write repository selection.')
    for item in repositories:
        repo, sep, permission = item.rpartition(':')
        if not (sep and permission in ('read','write') and re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repo)):
            add(report,'github','repository selection','failed','Use OWNER/REPO:read or OWNER/REPO:write.');continue
        gh = tools.get('gh',{}).get('path'); git = tools.get('git',{}).get('path')
        if gh:
            try:
                p = invoke([gh,'api','--hostname','github.com','repos/'+repo],env)
                require(p.returncode == 0, 'Repository API access unavailable: missing permission, sign-in or network; exact cause unconfirmed.')
                d = json.loads(p.stdout); key = 'pull' if permission == 'read' else 'push'
                require(isinstance(d,dict) and isinstance(d.get('permissions',{}),dict),'Repository API response is malformed; authority unconfirmed.')
                require(str(d.get('full_name','')).lower() == repo.lower(),'Repository API identity differs from the selected owner/name.')
                granted = d.get('permissions',{}).get(key)
                if permission == 'read' and granted is not True:
                    # Installation tokens may expose false repository-role flags despite Contents:read.
                    branch = d.get('default_branch')
                    require(isinstance(branch,str) and branch,'Repository default branch unavailable; API content-read authority unconfirmed.')
                    ref = invoke([gh,'api','--hostname','github.com','repos/'+repo+'/git/ref/heads/'+urllib.parse.quote(branch,safe='')],env)
                    require(ref.returncode == 0,'Repository content-read API unavailable; permission/network cause unconfirmed.')
                    observed = json.loads(ref.stdout)
                    require(isinstance(observed,dict) and observed.get('ref') == 'refs/heads/'+branch and isinstance(observed.get('object'),dict) and valid_oid(observed['object'].get('sha')),'Repository content-read API returned no matching branch identity.')
                    granted = True
                if granted is True:
                    add(report,'github','repository '+repo,'passed','Live API confirms '+permission+' permission; future push/protection outcome is not guaranteed.',api_response='success',repository=repo,permission=permission,granted=True)
                elif granted is False:
                    add(report,'github','repository '+repo,'failed','Live repository API confirms '+permission+' permission is absent.','Ask the repository owner for the required access; do not publish yet.',api_response='success',repository=repo,permission=permission,granted=False)
                else:
                    add(report,'github','repository '+repo,'failed','Repository '+permission+' authority is unconfirmed in the successful live API response.','Confirm token and repository authority with the owner before continuing.',api_response='success',repository=repo,permission=permission,granted=None)
            except (ValueError,OSError,subprocess.SubprocessError) as e:
                add(report,'github','repository '+repo,'failed',str(e),'Use gh auth login/refresh or ask the owner for the required repository access; do not publish yet.')
        else: add(report,'github','repository '+repo,'blocked','GitHub CLI not selected.','Complete explicit tool setup.')
        if git:
            try:
                p = invoke([git,'ls-remote','--exit-code','https://github.com/'+repo+'.git','HEAD'],env)
                require(p.returncode == 0 and re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})\s+HEAD\s*',p.stdout), 'Git HTTPS access failed or repository has no HEAD; authentication/network/ref cause unconfirmed.')
                add(report,'git','HTTPS '+repo,'passed','Selected Git reads the repository HEAD without prompts.')
            except (ValueError,OSError,subprocess.SubprocessError) as e:
                add(report,'git','HTTPS '+repo,'failed',str(e),'Run gh auth setup-git for your selected GitHub account or repair your HTTPS credential helper; verify the exact URL.')
        else: add(report,'git','HTTPS '+repo,'blocked','Git executable unavailable.','Select Git, then rerun.')


def module_at(name, file):
    spec = importlib.util.spec_from_file_location(name,file); m = importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def machine_binding(connection,native,env):
    p = invoke([native,'system','connection','list','--format','json'],env)
    require(p.returncode == 0,'Cannot inspect selected Podman connection identity.')
    connections = [c for c in json.loads(p.stdout) if c['Name'] == connection]
    require(len(connections) == 1 and connections[0].get('IsMachine'), 'Selected connection is not a verified native macOS Podman machine connection.')
    p = invoke([native,'machine','list','--format','json'],env)
    require(p.returncode == 0,'Cannot list native Podman VMs; no VM was created or started.')
    machine_names=[m['Name'] for m in json.loads(p.stdout)]
    require(machine_names,'No native Podman VM exists; use the explicit create/start instructions.')
    p = invoke([native,'machine','inspect',*machine_names],env)
    require(p.returncode == 0,'Cannot inspect selected Podman VM; no VM was created or started.')
    machines = [m for m in json.loads(p.stdout) if m.get('SSHConfig',{}).get('Port') == urllib.parse.urlsplit(connections[0]['URI']).port]
    require(len(machines) == 1 and machines[0].get('State') == 'running','Selected connection has no unique running native VM binding.')
    return machines[0]['Name']

def instance_binding(target, tools, env, machine=None):
    lab = module_at('foundation_native_lab', ROOT/'scripts/apex-lab.py')
    cache = lab.Cache(target['password_file']); data = cache.read(); record = data['stacks'][target['password_record']]
    connection, lab_id, stack = target['password_record'].split('/')
    require(connection == target['podman_connection'], 'Selected instance record belongs to a different Podman connection.')
    require(record['active'], 'Selected cached record is inactive; inspect actual resources before selecting it.')
    require(int(re.search(r'^//127\.0\.0\.1:([0-9]+)/',target['service'])[1]) == record['db_port'], 'Oracle Net endpoint differs from the selected instance record.')
    require(urllib.parse.urlsplit(target['ords']).port == record['http_port'], 'ORDS HTTP endpoint differs from the selected instance record; crossed instance refused.')
    native = tools['podman']['path']; names = lab.names(lab_id,stack)['container']; objects = []
    machine = machine or machine_binding(connection,native,env)
    for name, internal, port in zip(names,('1521/tcp','8080/tcp'),(record['db_port'],record['http_port'])):
        p = invoke([native,'--connection',connection,'inspect',name],env)
        require(p.returncode == 0, 'Selected container '+name+' unavailable. Inspect/start the intended existing stack explicitly; readiness created nothing.')
        obj = json.loads(p.stdout)[0]; labels = obj.get('Config',{}).get('Labels',{})
        require(labels.get('io.apex-cicd.lab') == lab_id and labels.get('io.apex-cicd.stack') == stack, 'Selected container ownership labels do not match the instance record: '+name)
        require(obj.get('State',{}).get('Running'), 'Selected container is stopped: '+name+'; choose explicit native start after inspection.')
        bindings = obj.get('NetworkSettings',{}).get('Ports',{}).get(internal,[])
        require({'HostIp':'127.0.0.1','HostPort':str(port)} in bindings, 'Native loopback binding differs from the selected endpoint: '+name)
        objects.append(obj)
    networks = [set(o.get('NetworkSettings',{}).get('Networks',{})) for o in objects]
    common = networks[0] & networks[1]
    require(common and any(objects[0]['NetworkSettings']['Networks'][n].get('NetworkID') and objects[0]['NetworkSettings']['Networks'][n].get('NetworkID') == objects[1]['NetworkSettings']['Networks'][n].get('NetworkID') for n in common), 'Selected Oracle/ORDS containers do not share a matching native network identity.')
    p = invoke([native,'--connection',connection,'exec',names[1],'ords','--config','/etc/ords/config','config','list'],env)
    require(p.returncode == 0, 'Cannot inspect native ORDS pool binding; readiness is not established.')
    setting = lambda key: re.search(r'(?m)^'+re.escape(key)+r'\s+(\S+)',p.stdout)
    require(setting('db.hostname') and setting('db.hostname')[1] == names[0] and setting('db.port') and setting('db.port')[1] == '1521' and setting('db.servicename') and setting('db.servicename')[1] == target['pdb'], 'Native ORDS pool does not bind to the selected Oracle container/PDB.')
    return record, 'connection='+connection+'; VM='+machine+' (running); database container='+names[0]+'; ORDS container='+names[1]+'; shared network='+','.join(sorted(common))+'; actual loopback ports/pool match selected record'


def target_read(report, path, tools, env, compatible):
    target = None; record = None; machine = None
    existing = module_at('foundation_existing_target',ROOT/'docs/training/scripts/existing_target.py')
    raw = None; fields_ok = False; endpoints_ok = False; credentials_ok = False
    try:
        raw = json.loads(private_path(path,existing=True).read_text())
        required = {'service','ords','database','pdb','password_file','password_record','podman_connection'}
        require(isinstance(raw,dict) and set(raw) == required,'Target descriptor requires exactly service, ords, database, pdb, password_file, password_record, podman_connection.')
        for field in sorted(required): require(isinstance(raw[field],str) and raw[field], 'Target field '+field+' must be a nonempty string.')
        require(all(re.fullmatch(existing.IDENTIFIER,raw[k]) for k in ('database','pdb')),'Expected database/PDB identifiers must be uppercase Oracle identifiers.')
        require(re.fullmatch(r'[a-z][a-z0-9-]*/[a-z][a-z0-9-]*/[a-z][a-z0-9-]*',raw['password_record']),'Invalid private instance record identity.')
        require(re.fullmatch(r'[a-z][a-z0-9-]{0,63}',raw['podman_connection']),'Invalid selected Podman connection identity.')
        require(raw['password_record'].split('/')[0] == raw['podman_connection'],'Private record belongs to a different selected connection.')
        private_path(raw['password_file'])
        fields_ok = True
        existing.validate_endpoints(raw); endpoints_ok = True; target = raw
        report['target'] = {k:target[k] for k in required}
        add(report,'target','descriptor','passed','Explicit Oracle Net '+target['service']+' and browser HTTP '+target['ords']+'; expected '+target['database']+'/'+target['pdb'])
    except (ValueError,OSError,KeyError,SystemExit) as e:
        add(report,'target','descriptor','failed',str(e),'Correct the private descriptor field types, identities and endpoints. No target was changed.')
    if fields_ok:
        try:
            private_path(raw['password_file'],existing=True);credentials_ok = True
            add(report,'credentials','private instance record file','passed','User-owned mode0600 private file; values omitted.')
        except (ValueError,OSError) as e:
            add(report,'credentials','private instance record file','failed',str(e),'Select the existing private instance password file; do not copy credentials into checkout scratch.')
        try:
            require(report['tools'].get('podman',{}).get('version') not in (None,'unconfirmed'),'Podman selection unavailable.')
            machine = machine_binding(raw['podman_connection'],tools['podman']['path'],env)
            add(report,'podman','selected connection/VM','passed',raw['podman_connection']+' maps to native running VM '+machine+'.')
        except (ValueError,OSError,KeyError,subprocess.SubprocessError) as e:
            add(report,'podman','selected connection/VM','failed',str(e),'Inspect podman system connection list and the selected VM; readiness never creates or starts it.')
    if target and credentials_ok and machine:
        try:
            record,binding = instance_binding(target,tools,env,machine)
            add(report,'podman','selected stack binding','passed',binding)
        except (ValueError,OSError,KeyError,subprocess.SubprocessError) as e:
            add(report,'podman','selected stack binding','failed',str(e),'Inspect native container/volume/network identities, selected instance record and ORDS pool. Use existing explicit install/start instructions only after inspection.')
    else:
        add(report,'podman','selected stack binding','blocked','Requires valid target fields, private instance file and running selected VM.','Correct upstream failures; no resource was created or changed.')
    # Valid HTTP endpoint remains independently detectable even when credentials/other fields fail.
    http_target = None
    if isinstance(raw,dict) and isinstance(raw.get('ords'),str):
        m = re.fullmatch(existing.ENDPOINTS['ords'],raw['ords'])
        if m and int(m[1]) <= 65535: http_target = {'ords':raw['ords']}
    if http_target:
        try:
            existing.check_ords(http_target)
            request = urllib.request.Request(http_target['ords'].replace('/ords/','/i/apex_version.txt'))
            with urllib.request.urlopen(request,timeout=10) as response: text = response.read(1024).decode()
            require(re.search(r'\b24\.2(?:\.|\s|$)',text),'APEX static version is not24.2; response does not establish the selected platform.')
            add(report,'http','ORDS/APEX static','passed','Live ORDS HTTP and APEX24.2 static response; stack binding is checked separately.')
        except (ValueError,OSError,subprocess.SubprocessError) as e:
            add(report,'http','ORDS/APEX static','failed','ORDS/APEX HTTP check failed; '+type(e).__name__,'Check browser HTTP port, ORDS/static installation and selected native pool. Oracle Net is not HTTP.')
    else: add(report,'http','ORDS/APEX static','blocked','No valid loopback HTTP endpoint.','Correct the ORDS URL; Oracle Net is not HTTP.')
    if not (target and record and compatible):
        add(report,'oracle','database/PDB/APEX','blocked','Requires valid target binding, credentials and compatible SQLcl/Java.','Correct upstream failures; no SQL operation was attempted.');return
    try:
        account = {'user':'SYS','password':record['passwords']['SYS_PASSWORD']}
        queries = """set heading off feedback off pages 0 serveroutput on
select 'FOUNDATION_DATABASE_RELEASE=' || version_full from v$instance;
select 'FOUNDATION_DB=' || upper(sys_context('USERENV','DB_UNIQUE_NAME')) || '/' || upper(sys_context('USERENV','CON_NAME')) from dual;
declare n number; begin
  select count(*) into n from dba_registry where comp_id='APEX' and status='VALID' and version like '24.2.%';
  if n <> 1 then raise_application_error(-20441,'Expected APEX24.2 VALID'); end if;
end;
/
"""
        output = existing.run_sql((tools['sqlcl']['path'],env),target,account,queries,'FOUNDATION_NATIVE_READY',sysdba=True)
        existing.check_apex_with(lambda sql,marker: existing.run_sql((tools['sqlcl']['path'],env),target,account,sql,marker,sysdba=True))
        safe = [x.strip() for x in output.splitlines() if re.fullmatch(r'FOUNDATION_(?:DATABASE_RELEASE=[0-9.]+|DB=[A-Z0-9_]+/[A-Z0-9_]+)',x.strip())]
        require(len(safe) == 2, 'Native identity/version observations are missing.')
        add(report,'oracle','database/PDB/APEX','passed','; '.join(safe)+'; APEX24.2 VALID; E1_DEV_C/LAB_USER ordinary unlocked account confirmed.')
    except (ValueError,OSError,KeyError,SystemExit,subprocess.SubprocessError) as e:
        codes = sorted(set(re.findall(r'(?:ORA|PLS|SP2)-[0-9]+',str(e))))
        add(report,'oracle','database/PDB/APEX','failed','Native identity/APEX check refused; '+(', '.join(codes) or 'cause unconfirmed; private native diagnostics suppressed'), 'Confirm expected database/PDB, private cached SYS password, APEX registry/workspace and ordinary account with the lab owner. No target state changed.')


def check(args, config, tools):
    report = report_base('check',args.config,args.lesson)
    if args.lesson in ('E27','E28') and (args.operation == 'database' or args.project or args.target):
        add(report,'route','explicit database selection','failed','Database readiness for E.27/E.28 is not implemented in this increment; no database checks were silently skipped.','Use the supported Git transfer/review/publication route without target options, or select E29/E30 for the supported local database check.')
        return report
    needed = ['bash','git','gh','python'] + (['java','sqlcl','podman'] if args.lesson in ('E29','E30') else [])
    env = probe_tools(report,tools,needed)
    try:
        validate_handoff({k:v for k,v in tools.items() if k in needed},env)
        add(report,'environment','selected command handoff','passed','PATH/JAVA_HOME resolve selected commands to the same executable identities probed above.')
    except (ValueError,OSError) as e: add(report,'environment','selected command handoff','failed',str(e),'Select tool bin directories that can coexist on PATH, then rerun.')
    try: check_repositories(report,args.repo,args.operation,tools,env)
    except ValueError as e: add(report,'github','repository selection','failed',str(e),'Select actual sender/review/receiver repositories explicitly.')
    if args.operation == 'review': check_review(report,args.repo,getattr(args,'review_pr',None),tools,env)
    if args.lesson in ('E29','E30'):
        compatible = False
        metadata = None
        try:
            metadata = project_build(args.project,tools.get('git',{}).get('path','git'))
            add(report,'compatibility','selected Git project','passed','HEAD '+metadata[2]+' requires SQLcl '+metadata[0]+'; qualified build '+metadata[1]+'.')
        except (ValueError,OSError,KeyError,subprocess.SubprocessError) as e:
            add(report,'compatibility','selected Git project','failed',str(e),'Select the actual native source; do not rewrite project metadata.')
        sql = report['tools'].get('sqlcl',{}); java = report['tools'].get('java',{})
        sql_ok = bool(metadata and sql.get('version') == metadata[0] and sql.get('build') == metadata[1])
        java_ok = java.get('build','').removesuffix('-LTS') == JAVA_BUILD
        if metadata:
            add(report,'compatibility','SQLcl release/build','passed' if sql_ok else 'failed',
                'Required '+metadata[0]+' build '+metadata[1]+'; observed '+str(sql.get('version','unconfirmed'))+' build '+str(sql.get('build','unconfirmed')),
                '' if sql_ok else 'Use setup --select sqlcl='+metadata[1]+' or an exact compatible executable, reapply env and rerun. Never rewrite metadata.')
        else: add(report,'compatibility','SQLcl release/build','blocked','Source requirement unknown.','Correct selected project metadata first.')
        add(report,'compatibility','Java lesson handoff','passed' if java_ok else 'failed','Required build '+JAVA_BUILD+'; observed '+str(java.get('build','unconfirmed')),
            '' if java_ok else 'Select Java build '+JAVA_BUILD+' or its retained compatible executable, then reapply env.')
        compatible = sql_ok and java_ok
        if args.target: target_read(report,args.target,tools,env,compatible)
        else: add(report,'oracle','database/PDB/APEX/ORDS','blocked','No --target descriptor selected.','Select the intended existing local stack’s private descriptor before native work.')
    return report


def render_html(report, saved=False):
    esc = lambda v: html.escape(str(v))
    title = 'Foundation '+('saved snapshot' if saved else report['action'])
    body = '<h1>'+esc(title)+'</h1><p>'+esc(report['timestamp'])+' · '+esc(report['platform'])+' · '+esc(report.get('lesson',''))+'</p>'
    body += '<p class="'+('ok' if report.get('ready') else 'fail')+'">'+('READY' if report.get('ready') else 'ACTION REQUIRED')+'</p><p>'+('Historical snapshot: no checks rerun; this is not current readiness.' if saved else 'Timestamped live observations; rerun before the dependent operation.')+'</p>'
    body += '<button onclick="window.print()">Print / Save PDF</button><h2>Selected tools</h2>'
    for name,v in report['tools'].items():
        body += '<section><h3>'+esc(name)+'</h3><p>Requested '+esc(v.get('requested','retained'))+' · resolved '+esc(v.get('resolved','existing'))+' · observed '+esc(v.get('version','unconfirmed'))+' '+esc(v.get('build',''))+'</p><code>'+esc(v.get('path',''))+'</code></section>'
    body += '<h2>Readiness results</h2>'
    for n,c in enumerate(report['checks'],1):
        body += '<section><h3>'+str(n)+'. '+esc(c['status'].upper()+' · '+c['stage']+' · '+c['resource'])+'</h3><p>'+esc(c['observed'])+'</p><p>'+esc(c['action'])+'</p></section>'
    body += '<h2>Configuration and next steps</h2><p>Private configuration: <code>'+esc(report['config'])+'</code></p>'
    if report.get('target'):
        t=report['target'];body+='<p>Oracle Net: '+esc(t['service'])+'<br>Browser HTTP: '+esc(t['ords'])+'</p><p>Private password file: '+esc(t['password_file'])+'<br>Record: '+esc(t['password_record'])+'. Password values are never included.</p>'
        connection,lab,stack=t['password_record'].split('/')
        command=shlex.join(['python3',str(ROOT/'scripts/apex-lab.py'),'password','--connection',connection,'--lab',lab,'--stack',stack,'--cache',t['password_file'],'get','SYS_PASSWORD'])
        body+='<p>Retrieve the SYS password only in your private terminal when needed:</p><pre>'+esc(command)+'</pre>'
    body += ''.join('<p>'+esc(x)+'</p>' for x in report['next'])
    return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+esc(title)+'</title><style>body{font:18px/1.55 system-ui;max-width:1080px;padding:32px;margin:auto;color:#18324b;background:#f7f9fc}h1{font-size:36px}h2{border-top:2px solid #d5e0eb;padding-top:20px}section{background:white;border:1px solid #d5e0eb;border-radius:8px;padding:12px 20px;margin:12px 0}code,pre{font:15px/1.5 monospace;overflow-wrap:anywhere;white-space:pre-wrap}button{font:inherit;padding:10px 20px}.ok{color:#17643b;font-weight:bold}.fail{color:#a53622;font-weight:bold}@media print{body{background:white;padding:0;font-size:12pt}button{display:none}section{break-inside:avoid}h2{break-after:avoid}}</style><body>'+body+'</body></html>\n'


def safe_output(path, data):
    p = Path(path).expanduser().absolute()
    require(not any(q.is_symlink() for q in (p,*p.parents)), 'Report output must not follow symlinks.')
    require(not p.exists(), 'Report already exists; choose a fresh output name instead of overwriting it.')
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x') as f: f.write(data)
    return p


def finish(report, args):
    report['ready'] = not any(c['status'] in ('failed','blocked') for c in report['checks'])
    print('\nFoundation '+report['action']+' — '+report['platform']+' — '+report['timestamp'])
    print('Private configuration: '+report['config'])
    for n,c in enumerate(report['checks'],1):
        print(f"{n:2}. {c['status'].upper():7} {c['stage']} / {c['resource']}: {c['observed']}")
        if c['action']: print('    Next: '+c['action'])
    for name,v in report['tools'].items(): print(name+': requested='+str(v.get('requested'))+' resolved='+str(v.get('resolved'))+' observed='+str(v.get('version'))+' build='+str(v.get('build',''))+' path='+str(v.get('path')))
    if report.get('target'):
        t=report['target']; print('Oracle Net: '+t['service']+'\nBrowser HTTP: '+t['ords']+'\nPrivate password file: '+t['password_file']+'\nPrivate record: '+t['password_record']+' (no values shown).')
        connection,lab,stack=t['password_record'].split('/')
        print('Private SYS retrieval when needed: '+shlex.join(['python3',str(ROOT/'scripts/apex-lab.py'),'password','--connection',connection,'--lab',lab,'--stack',stack,'--cache',t['password_file'],'get','SYS_PASSWORD']))
    base = Path(args.output).expanduser() if args.output else Path.home()/'.local/state/apex-cicd/reports'/('foundation-'+dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'))
    require(base.suffix not in ('.html','.json'), '--output is a basename without .html/.json.')
    safe_output(str(base)+'.json',json.dumps(report,indent=2)+'\n')
    print('Snapshot: '+str(base)+'.json')
    if not args.no_html:
        safe_output(str(base)+'.html',render_html(report));print('Keep / print HTML: '+str(base)+'.html')
    print('FOUNDATION_READY' if report['ready'] else 'FOUNDATION_ACTION_REQUIRED — resolve listed failures/blocked checks before continuing.')
    return 0 if report['ready'] else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('setup','check','env','report'))
    parser.add_argument('--config',default=str(DEFAULT_CONFIG))
    parser.add_argument('--use',action='append',default=[],metavar='TOOL=/absolute/path')
    parser.add_argument('--select',action='append',default=[],metavar='TOOL=VERSION')
    parser.add_argument('--tools',default=','.join(FORMULAE),help='Comma-separated tools for explicit setup; new selections default latest stable.')
    parser.add_argument('--lesson',choices=('E27','E28','E29','E30'),default='E27')
    parser.add_argument('--operation',choices=('transfer','review','publish','database'),default='transfer')
    parser.add_argument('--repo',action='append',default=[],metavar='OWNER/REPO:read|write')
    parser.add_argument('--review-pr',type=int,help='Actual selected pull request number for review readiness.')
    parser.add_argument('--project',type=Path); parser.add_argument('--target',type=Path)
    parser.add_argument('--output'); parser.add_argument('--no-html',action='store_true')
    parser.add_argument('--snapshot',type=Path); parser.add_argument('--html',type=Path)
    args = parser.parse_args(argv)
    require(platform.system() == 'Darwin','Unsupported platform: macOS only. Windows/Linux implementation is deferred; no native installation attempted.')
    if args.action == 'report':
        require(args.snapshot and args.html,'Use report --snapshot SAVED.json --html NEW.html; no tools or lab are probed.')
        report=json.loads(args.snapshot.read_text());require(report.get('schema') == 1,'Unknown snapshot schema.')
        safe_output(args.html,render_html(report,saved=True));print('Saved historical HTML: '+str(args.html));return 0
    config=load_config(args.config); tools=dict(config['tools']); uses=assignments(args.use,'/absolute/path'); selections=assignments(args.select,'VERSION')
    require(not uses.keys() & selections.keys(),'Select either --use or --select for a tool, not both.')
    for name,path in uses.items(): tools[name]={'path':path,'requested':'retained explicit executable','resolved':'existing','source':'learner selection'}
    if args.action == 'env':
        require(not selections,'env never installs; run setup for version selection.')
        require(tools,'No selected tools; run explicit setup first.')
        env=validate_handoff({k:v for k,v in tools.items() if k in args.tools.split(',')});print('export PATH='+shlex.quote(env['PATH']))
        if env.get('JAVA_HOME'): print('export JAVA_HOME='+shlex.quote(env['JAVA_HOME']))
        if 'sqlcl' in tools and 'sqlcl' in args.tools.split(','): print('export FOUNDATION_SQLCL_BIN='+shlex.quote(tools['sqlcl']['path']))
        return 0
    if args.action == 'check':
        require(not selections,'Readiness never installs tools; use setup --select first.')
        return finish(check(args,config,tools),args)
    report=report_base('setup',args.config); names=args.tools.split(',')
    require(names and len(set(names)) == len(names) and all(x in FORMULAE for x in names),'--tools must list known, distinct tool names.')
    require((set(uses)|set(selections)) <= set(names),'--tools must include every explicit selection.')
    planned=[]
    # Resolve all requests before the first installation so unavailable versions cannot silently fall back.
    for name in names:
        if name in uses or (name in tools and name not in selections): continue
        try:
            print('Resolving native tool '+name+' request '+selections.get(name,'latest-stable'),flush=True)
            item=native_selection(name,None if selections.get(name) == 'latest-stable' else selections.get(name));planned.append(item)
            report['tools'][name]={k:item[k] for k in ('requested','resolved','source')}|{'path':'','version':'unconfirmed','build':''}
        except (ValueError,OSError,subprocess.SubprocessError) as e:
            report['tools'][name]={'requested':selections.get(name,'latest-stable'),'resolved':'unavailable','path':'','version':'unconfirmed','build':''}
            add(report,'selection','tool '+name,'failed',str(e),'Choose an available exact version or compatible retained executable.')
    if not report['checks']:
        for item in planned:
            name=item['tool']
            try:
                path=install(item);tools[name]={k:item[k] for k in ('requested','resolved','source')}|{'path':path}
                add(report,'installation','tool '+name,'passed','Native installer completed; requested '+item['requested']+' resolved '+item['resolved'])
            except (ValueError,OSError,subprocess.SubprocessError) as e: add(report,'installation','tool '+name,'failed',str(e),'Inspect the native installer and retry explicitly.')
    env=probe_tools(report,tools,names)
    try: validate_handoff(tools)
    except (ValueError,OSError) as e: add(report,'environment','selected command handoff','failed',str(e),'Choose compatible bin directories or a separate configuration; no environment was exported.')
    if not any(x['status']=='failed' for x in report['checks']):
        save_private(args.config,{'version':1,'tools':tools})
        add(report,'configuration','private tool selections','passed','Saved explicit paths outside checkout scratch; use foundation.sh env in each Bash terminal.')
    else: add(report,'configuration','private tool selections','blocked','Configuration preserved because setup did not fully validate.','Resolve every failed selection and rerun.')
    report['next'].insert(0,'Tool setup does not create/start a database. Choose lesson/source-compatible versions before native PROJECT work; newest SQLcl/Java can coexist with qualified versions.')
    return finish(report,args)


if __name__ == '__main__':
    try: sys.exit(main())
    except (ValueError,OSError,KeyError,subprocess.SubprocessError,json.JSONDecodeError) as e:
        print('FOUNDATION_REFUSED: '+str(e),file=sys.stderr);sys.exit(2)
