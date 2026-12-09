"""Provision a disposable local Podman author and its Git-excluded clone-local input."""
import argparse
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile

PROJECT = Path(__file__).resolve().parents[2]
SCHEMA = 'E30_AUTHOR_REPLAY'
APP = 830003
WORKSPACE = 'E1_DEV_C'
TAG = 'training-bug69-legacy'
REPO = 'rstyczynski/APEX_CICD_E.29_Foundation_2x'


def run(args, **kw):
    return subprocess.run(args, check=True, **kw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path)
    args = parser.parse_args()
    directory = (args.directory or Path(tempfile.mkdtemp(prefix='e30-author-replay-')) / 'foundation1').resolve()
    if directory.exists():
        parser.error('Choose an absent clone directory; existing work is never overwritten')
    directory.parent.mkdir(parents=True, exist_ok=True)
    run(['git', 'clone', '--quiet', '--branch', TAG, '--single-branch',
         'https://github.com/' + REPO + '.git', str(directory)])
    run(['git', '-C', str(directory), 'switch', '-c', 'author-replay'])
    run(['git', '-C', str(directory), 'config', 'user.name', 'Foundation training'])
    run(['git', '-C', str(directory), 'config', 'user.email', 'foundation-training@example.invalid'])
    private = directory / '.tutorial-local'
    private.mkdir(mode=0o700)
    with (directory / '.git/info/exclude').open('a') as f:
        f.write('\n/.tutorial-local/\n')
    credential = private / 'role-input.json'
    run(['git', '-C', str(directory), 'check-ignore', '--quiet', str(credential)])
    password = secrets.token_urlsafe(27)
    descriptor = os.open(credential, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(descriptor, 'w') as f:
        json.dump({'author': {'user': SCHEMA, 'password': password}}, f)
        f.write('\n')
    # Native PROJECT remaps the immutable release's source schema/application.
    mapping = private / 'mapping.properties'
    mapping.write_text(f'apex.829001.schema:{SCHEMA}\napex.829001.workspace:{WORKSPACE}\n'
                       f'apex.829001.appId:{APP}\napex.829001.alias:E30-AUTHOR-REPLAY\n')
    (private / 'connection-check.sql').write_text(
        "set serveroutput on\nbegin\n"
        "if user <> 'E30_AUTHOR_REPLAY' then raise_application_error(-20460,'Wrong author schema'); end if;\n"
        "dbms_output.put_line('E30_AUTHOR_CONNECTION_PASS');\nend;\n/\n"
        "select application_id,owner from apex_applications where application_id=830003;\n")
    try:
        sys.path.insert(0, str(PROJECT / 'sprint-work/E.29'))
        from prepare_replay import provision
        provision('apex-cicd', 'apex-db', WORKSPACE, SCHEMA, APP, password)
    except BaseException:
        # Never leave a newly generated password file behind on refused provisioning.
        credential.unlink(missing_ok=True)
        raise
    # Export schema metadata changes intentionally; SQLcl release/build stays pinned.
    config = directory / '.dbtools/project.config.json'
    data = json.loads(config.read_text())
    if data['sqlcl']['version'] != '25.4.1.0':
        raise SystemExit('Unexpected project SQLcl version; stop without changing the pin')
    data['schemas'] = [SCHEMA]
    config.write_text(json.dumps(data, indent=2) + '\n')
    artifact = private / 'artifact'
    run(['gh', 'release', 'download', TAG, '-R', REPO, '-D', str(artifact)])
    zipfile = artifact / 'e29-baseline-bug69-1.1.4.zip'
    # Verify against pristine tag metadata; working schema selection does not change archive bytes.
    run([sys.executable, str(PROJECT / 'sprint-work/E.29/verify_artifact.py'),
         str(directory), TAG, str(zipfile), str(private / 'artifact-verification.json')])
    env = os.environ.copy()
    env['E29_TRANSIENT_INPUT'] = str(credential)
    native = PROJECT / 'sprint-work/E.30/native.py'
    run([sys.executable, str(native), str(directory), str(PROJECT / 'progress/E.30/tests/deploy.sql'),
         str(private / 'baseline-deploy.log'), '--role', 'author',
         '--sql-argument', str(mapping), '--sql-argument', str(zipfile)], cwd=PROJECT, env=env)
    run([sys.executable, str(native), str(directory), str(private / 'connection-check.sql'),
         str(private / 'connection-check.log'), '--role', 'author'], cwd=PROJECT, env=env)
    baseline_export = private / 'export-baseline.sql'
    baseline_export.write_text('project export\n')
    run([sys.executable, str(native), str(directory), str(baseline_export),
         str(private / 'export-baseline.log'), '--role', 'author'], cwd=PROJECT, env=env)
    run(['git', '-C', str(directory), 'add', 'src', '.dbtools/project.config.json'])
    run(['git', '-C', str(directory), 'commit', '-m', 'Prepare isolated native author source baseline'])
    for branch in ('release', 'develop'):
        run(['git', '-C', str(directory), 'branch', branch])
    print('Prepared clone: ' + str(directory))
    print('Private role input: ' + str(credential))
    print('Cleanup: python3 docs/training/scripts/cleanup_target.py e30-author')
    print('After cleanup, delete this clone to remove its local credentials and downloads.')


if __name__ == '__main__':
    main()
