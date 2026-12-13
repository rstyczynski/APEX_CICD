"""Real disposable Podman/Oracle qualification. No simulated acceptance or cached pass."""
import argparse
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'progress/E.31/tests'
spec = importlib.util.spec_from_file_location('apex_lab', ROOT / 'scripts/apex-lab.py')
lab = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab)
CACHE = str(Path.home() / '.config/apex-cicd-e31/passwords.json')
BASE = ['--lab', 'e31lab', '--connection', 'apex-cicd', '--cache', CACHE]
P = lab.Podman('apex-cicd')
STAMP = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')


def run(command, expected=0):
    print('EXECUTE ' + ' '.join(map(str, command)), flush=True)
    lines = []
    with subprocess.Popen(command, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT) as process:
        for line in process.stdout:
            lines.append(line); print(line, end='', flush=True)
        status = process.wait()
    assert (status == 0) == (expected == 0), 'Unexpected native command outcome'
    return ''.join(lines)


def init(stack, apex, replace=False, workspace=True):
    port = {'alpha': (31521, 38080), 'beta': (31522, 38081), 'gamma': (31523, 38082), 'delta': (31524, 38083)}[stack]
    entry = ['bash','docs/training/scripts/setup-apex-lab.sh','--install'] if workspace else ['bash','scripts/cicd-walkthrough-apex-init.sh']
    command = [*entry, *BASE, '--stack', stack,
               '--database-version', '23.26.3', '--apex-version', apex, '--db-port', str(port[0]), '--http-port', str(port[1])]
    if replace: command += ['--replace']
    run(command)



def update_password(stack, account, value):
    result = subprocess.run(['python3','scripts/apex-lab.py','password',*BASE,'--stack',stack,'update',account,'--stdin'],input=value+'\n',text=True,capture_output=True,cwd=ROOT)
    assert result.returncode == 0 and value not in result.stdout + result.stderr


def record(stack):
    c = lab.Cache(CACHE)
    data = c.read()['stacks']['apex-cicd/e31lab/' + stack]
    args = lab.parser().parse_args(['verify', *BASE, '--stack', stack])
    args.db_port = data['db_port']; args.http_port = data['http_port']; args.apex_version = data['apex_version']; args.database_version = data['database_version']
    return args, data


def sql(stack, statement, expected_lines=()):
    a, r = record(stack)
    return lab.sql_private(a, r, 'alter session set container=FREEPDB1;\n' + statement, expected_lines=expected_lines)


def sentinel(stack, create=False):
    if create:
        sql(stack, "create table system.e31_retained_data (message varchar2(100));\ninsert into system.e31_retained_data values ('retained-" + stack + "');\ncommit;")
    sql(stack, 'select message from system.e31_retained_data;', expected_lines=('retained-'+stack,))
    print('SQL_SENTINEL_PASS ' + stack, flush=True)


def retained():
    statement = "whenever sqlerror exit failure\nset heading off feedback off pages 0\nalter session set container=FREEPDB1;\nselect workspace_name || ':' || user_name || ':' || to_char(date_created,'YYYYMMDDHH24MISS') || ':' || to_char(date_last_updated,'YYYYMMDDHH24MISS') || ':' || account_locked from apex_workspace_apex_users where workspace_name='E1_DEV_C' and user_name='LAB_USER';\nexit\n"
    r = P.run('exec', '-i', 'apex-db', 'sqlplus', '-s', '/', 'as', 'sysdba', input=statement)
    assert 'ORA-' not in r.stdout
    return r.stdout.strip()


def capture_pause(stage):
    print('CAPTURE_READY ' + stage, flush=True)
    if os.environ.get('E31_CAPTURE_PAUSES') != '1': return
    marker = EVIDENCE / ('capture-' + stage + '.waiting')
    marker.write_text('Live native stage ready; remove after direct viewport captures. No password values.\n')
    until = time.monotonic() + 1800
    while marker.exists():
        if time.monotonic() > until: raise RuntimeError('Capture coordination timed out; resumable live state retained.')
        time.sleep(1)


def absent(stack):
    for kind, ns in lab.names('e31lab', stack).items():
        for name in ns: assert P.inspect(kind, name) is None, name
    print('NATIVE_REMOVAL_PASS ' + stack + ': containers, data/config/static volumes, network and secret absent', flush=True)


def unrelated_check():
    assert P.run('exec', 'e31-unrelated', 'cat', '/data/marker').stdout.strip() == 'unrelated-retained'
    print('UNRELATED_DATA_PASS', flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--phase', choices=('first', 'preserve', 'selective', 'default', 'all'), help='Development step only; omitted runs the full fresh acceptance sequence.')
    args = ap.parse_args()
    initial = retained()
    expected = (EVIDENCE / 'retained-workspace-before.log').read_text().strip()
    assert initial == expected, 'Existing retained workspace fingerprint changed before qualification.'
    phases = [args.phase] if args.phase else ['first', 'preserve', 'selective', 'default', 'all']
    if not args.phase:
        current, _ = lab.cleanup_plan(P, 'e31lab')
        assert not current, 'Final qualification requires a fresh disposable e31lab; inspect before reset.'
    for phase in phases:
        if phase == 'first':
            # Unrelated real Podman workload with persistent data, deliberately unlabelled.
            assert P.inspect('container', 'e31-unrelated') is None
            assert P.inspect('volume', 'e31-unrelated-data') is None
            image = P.run('image', 'inspect', 'docker.io/library/alpine:3.22', '--format', '{{.Id}}').stdout.strip()
            P.run('volume', 'create', 'e31-unrelated-data')
            P.run('run', '-d', '--name', 'e31-unrelated', '-v', 'e31-unrelated-data:/data', image, 'sh', '-c', 'echo unrelated-retained >/data/marker; exec sleep 7200')
            init('alpha', '24.2'); sentinel('alpha', create=True); unrelated_check(); capture_pause('first')
        elif phase == 'preserve':
            sentinel('alpha')
            P.run('volume','create','e31lab-collision-data')
            refusal=run(['bash','scripts/cicd-walkthrough-apex-init.sh',*BASE,'--stack','collision','--db-port','31529','--http-port','38089'])
            assert 'STACK_EXISTS' in refusal and 'Persistent Podman volume' in refusal and '--replace' in refusal
            assert P.inspect('volume','e31lab-collision-data') is not None
            P.run('volume','rm','e31lab-collision-data')
            P.run('network', 'connect', 'e31lab-alpha-net', 'e31-unrelated')
            before = {name:P.inspect(kind,name) for kind,ns in lab.names('e31lab','alpha').items() for name in ns}
            output = run(['bash','scripts/apex-destroy.sh',*BASE,'--stack','alpha'], expected=1)
            assert 'Untargeted container uses selected network' in output
            for kind,ns in lab.names('e31lab','alpha').items():
                for name in ns: assert lab.native_identity(kind,P.inspect(kind,name)) == lab.native_identity(kind,before[name])
            sentinel('alpha'); unrelated_check()
            run(['python3','scripts/apex-lab.py','list',*BASE])
            init('beta', '26.1')
            P.run('network', 'disconnect', 'e31lab-alpha-net', 'e31-unrelated')
            sentinel('alpha'); sentinel('beta', create=True)
            run(['python3', 'scripts/apex-lab.py', 'verify', *BASE, '--stack', 'alpha'])
            run(['python3', 'scripts/apex-lab.py', 'verify', *BASE, '--stack', 'beta'])
            mismatch = run(['python3', 'scripts/apex-lab.py', 'verify', *BASE, '--stack', 'beta', '--expect-apex', '24.2'], expected=1)
            assert 'Expected APEX 24.2 VALID' in mismatch
            # Actual manual SYSTEM password change, cache mismatch refusal, stdin update, recovery.
            a, r = record('beta'); changed = 'Aa1_' + lab.secrets.token_hex(12) + "$&'()"
            lab.sql_private(a, r, 'alter session set container=CDB$ROOT;\nalter user SYSTEM identified by "' + changed + '" container=all;', redact=(changed,))
            stale = run(['python3', 'scripts/apex-lab.py', 'verify', *BASE, '--stack', 'beta'], expected=1)
            assert 'ORA-01017' in stale or 'ORA-01045' in stale
            result = subprocess.run(['python3', 'scripts/apex-lab.py', 'password', *BASE, '--stack', 'beta', 'update', 'ORACLE_PASSWORD', '--stdin'], input=changed+'\n', text=True, capture_output=True, cwd=ROOT)
            assert result.returncode == 0 and changed not in result.stdout + result.stderr
            run(['python3', 'scripts/apex-lab.py', 'verify', *BASE, '--stack', 'beta'])
            # The native ORDS runtime account has an independent supplied default.
            a,r=record('beta');runtime=r['passwords']['ORDS_PUBLIC_USER_PASSWORD']
            listener='Aa1_'+lab.secrets.token_hex(12)+"$&'()"
            lab.sql_private(a,r,'alter session set container=FREEPDB1;\nalter user APEX_LISTENER identified by "'+listener+'";',redact=(listener,))
            stale_listener=run(['python3','scripts/apex-lab.py','verify',*BASE,'--stack','beta'],expected=1)
            assert 'ORA-01017' in stale_listener
            update_password('beta','ORDS_PASSWORD',listener)
            assert record('beta')[1]['passwords']['ORDS_PUBLIC_USER_PASSWORD']==runtime
            run(['python3','scripts/apex-lab.py','verify',*BASE,'--stack','beta'])
            print('PRIVATE_LISTENER_ROTATION_PASS: runtime default retained and authenticated independently',flush=True)
            wrong_runtime='Aa1_'+lab.secrets.token_hex(18)
            update_password('beta','ORDS_PUBLIC_USER_PASSWORD',wrong_runtime)
            bad_runtime=run(['python3','scripts/apex-lab.py','verify',*BASE,'--stack','beta'],expected=1)
            assert 'ORA-01017' in bad_runtime
            update_password('beta','ORDS_PUBLIC_USER_PASSWORD',runtime)
            run(['python3','scripts/apex-lab.py','verify',*BASE,'--stack','beta'])
            print('PRIVATE_RUNTIME_CACHE_RECOVERY_PASS: wrong runtime cache refused; correction authenticated',flush=True)
            assert lab.Cache(CACHE).path.stat().st_mode & 0o777 == 0o600
            unrelated_check(); capture_pause('preserved')
        elif phase == 'selective':
            run(['bash', 'scripts/apex-destroy.sh', *BASE, '--stack', 'beta'])
            absent('beta'); sentinel('alpha'); unrelated_check(); capture_pause('selective')
            # Recreate a second native target before existing-stack reporting and selected replacement.
            init('beta', '26.1'); sentinel('beta', create=True)
        elif phase == 'default':
            old = {stack: P.inspect('volume', lab.names('e31lab', stack)['volume'][0])['CreatedAt'] for stack in ('alpha', 'beta')}
            sentinel('alpha'); sentinel('beta')
            info=run(['bash','docs/training/scripts/setup-apex-lab.sh','--install',*BASE,'--stack','alpha'])
            assert 'STACK_EXISTS apex-cicd/e31lab/alpha' in info and '--replace' in info
            sentinel('alpha'); sentinel('beta')
            for stack in ('alpha','beta'):
                assert P.inspect('volume',lab.names('e31lab',stack)['volume'][0])['CreatedAt']==old[stack]
            init('gamma', '24.2', workspace=False)
            absent_user=run(['python3','scripts/apex-lab.py','password',*BASE,'--stack','gamma','get','LAB_USER'],expected=1)
            assert 'not provisioned' in absent_user
            needs_workspace=run(['bash','docs/training/scripts/setup-apex-lab.sh','--check',*BASE,'--stack','gamma'],expected=1)
            assert 'no Foundation workspace' in needs_workspace
            sentinel('alpha'); sentinel('beta')
            init('alpha', '24.2', replace=True)
            sql('alpha', "select count(*) from dba_tables where owner='SYSTEM' and table_name='E31_RETAINED_DATA';", expected_lines=('0',))
            sentinel('beta')
            assert P.inspect('volume',lab.names('e31lab','beta')['volume'][0])['CreatedAt']==old['beta']
            sql('gamma', "select count(*) from dba_tables where owner='SYSTEM' and table_name='E31_RETAINED_DATA';", expected_lines=('0',))
            sentinel('gamma', create=True); unrelated_check(); capture_pause('default')
        elif phase == 'all':
            init('delta', '26.1'); sentinel('delta', create=True); sentinel('gamma')
            run(['bash', 'scripts/apex-destroy.sh', *BASE, '--all'])
            absent('alpha'); absent('beta'); absent('gamma'); absent('delta'); unrelated_check(); capture_pause('all')
            P.run('stop', 'e31-unrelated'); P.run('rm', 'e31-unrelated'); P.run('volume', 'rm', 'e31-unrelated-data')
        assert retained() == initial, 'Retained original workspace fingerprint changed.'
        (EVIDENCE / ('live-' + phase + '-' + STAMP + '.json')).write_text(json.dumps({'phase': phase, 'time': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'result': 'pass', 'retained_workspace_unchanged': True, 'type': 'real Podman/Oracle execution', 'development_step_only': bool(args.phase)}, indent=2)+'\n')
    print('LIVE_' + ('DEVELOPMENT_STEP_PASS' if args.phase else 'ACCEPTANCE_PASS') + ': native state and private authentication, no simulated acceptance.', flush=True)


if __name__ == '__main__': main()
