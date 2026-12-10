"""Create the Foundation tutorial workspace and ordinary browser account."""

import argparse
from getpass import getpass
from pathlib import Path
import re
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify the workspace and account without changing Oracle.')
    args = parser.parse_args()
    password = None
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
        ['podman', '--connection', 'apex-cicd', 'exec', '-i', '--user', 'oracle',
         'apex-db', 'sqlplus', '-s', '/', 'as', 'sysdba'],
        input=sql, text=True, capture_output=True, timeout=90,
    )
    output = result.stdout + result.stderr
    if password is not None:
        output = output.replace(password, '[REDACTED]')
    if result.returncode or 'APEX_TRAINING_WORKSPACE_READY' not in output:
        raise SystemExit(output.strip() or 'Oracle refused workspace provisioning.')
    print('APEX_TRAINING_WORKSPACE_READY: E1_DEV_C / LAB_USER')


if __name__ == '__main__':
    main()
