"""Create the Foundation tutorial workspace and ordinary browser account."""

import argparse
from getpass import getpass
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
from tempfile import NamedTemporaryFile


def stage_password(file, password):
    if file.is_symlink() or (file.exists() and not file.is_file()):
        raise SystemExit('Choose a regular file for the LAB_USER credentials.')
    file.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    data = json.loads(file.read_text()) if file.exists() else {}
    if not isinstance(data, dict):
        raise SystemExit('The credential file must contain a JSON object.')
    data['LAB_USER'] = password
    with NamedTemporaryFile('w', dir=file.parent, prefix='.lab-user-pending-', delete=False) as staged:
        json.dump(data, staged, indent=2)
        staged.write('\n')
        staged.flush()
        os.fsync(staged.fileno())
        return Path(staged.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--password-stdin', action='store_true', help='Read one generated password privately from stdin.')
    mode.add_argument('--check', action='store_true', help='Verify the workspace and account without changing Oracle.')
    mode.add_argument('--secrets-file', type=Path, help='Generate the LAB_USER password and save it in this JSON file.')
    args = parser.parse_args()
    password = None
    staged = None
    if args.check:
        sql = """whenever oserror exit failure rollback
whenever sqlerror exit failure rollback
alter session set container=FREEPDB1;
declare
  account_count number;
begin
  select count(*) into account_count
  from apex_workspace_apex_users
  where workspace_name = 'E1_DEV_C' and user_name = 'LAB_USER'
    and is_admin = 'No' and is_application_developer = 'No' and account_locked = 'No';
  if account_count <> 1 then
    raise_application_error(-20432, 'E1_DEV_C needs an unlocked ordinary LAB_USER account');
  end if;
end;
/
prompt APEX_TRAINING_WORKSPACE_READY
exit success
"""
    elif args.password_stdin:
        password = sys.stdin.readline().rstrip('\r\n')
        if not re.fullmatch(r'[A-Za-z0-9_#!-]{16,64}', password):
            raise SystemExit('Invalid private LAB_USER input.')
        sql = Path(__file__).with_suffix('.sql').read_text().replace('__LAB_PASSWORD__', password)
    elif args.secrets_file:
        password = 'Aa1_' + secrets.token_hex(18)
        staged = stage_password(args.secrets_file, password)
        sql = Path(__file__).with_suffix('.sql').read_text().replace('__LAB_PASSWORD__', password)
    else:
        if not sys.stdin.isatty():
            raise SystemExit('Run from a private interactive terminal to enter the browser password.')
        print('Choose 16–64 characters using letters, digits, or _#!-.')
        while True:
            password = getpass('New LAB_USER password from your password manager: ')
            if not re.fullmatch(r'[A-Za-z0-9_#!-]{16,64}', password):
                print('Use 16–64 characters from the allowed set. Try again.', file=sys.stderr)
                continue
            if getpass('Confirm the LAB_USER password: ') == password:
                break
            print('Passwords differ. Try again.', file=sys.stderr)
        sql = Path(__file__).with_suffix('.sql').read_text().replace('__LAB_PASSWORD__', password)

    result = subprocess.run(
        ['podman', '--connection', os.environ.get('APEX_PODMAN_CONNECTION', 'apex-cicd'), 'exec', '-i', '--user', 'oracle',
         os.environ.get('APEX_DB_CONTAINER', 'apex-db'), 'sqlplus', '-s', '/', 'as', 'sysdba'],
        input=sql, text=True, capture_output=True, timeout=90,
    )
    output = result.stdout + result.stderr
    if password is not None:
        output = output.replace(password, '[REDACTED]')
    if result.returncode or 'APEX_TRAINING_WORKSPACE_READY' not in output or re.search(r'(?m)^\s*(ORA|PLS|SP2)-', output):
        if staged is not None:
            print(f'Oracle did not confirm setup. The private pending record is {staged}.', file=sys.stderr)
        raise SystemExit(output.strip() or 'Oracle refused workspace provisioning.')
    if staged is not None:
        staged.replace(args.secrets_file)
        print(f'Saved LAB_USER password in {args.secrets_file}.')
    print('APEX_TRAINING_WORKSPACE_READY: E1_DEV_C / LAB_USER')


if __name__ == '__main__':
    main()
