"""Prepare and clean the E.29 APEX target through its Oracle PDB service."""

import argparse
import json
import os
from pathlib import Path
import secrets
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'docs/training/scripts'))
from existing_target import administrator, check_apex, configured_target, qualified_sqlcl, run_sql


LOCAL_TARGET = {
    'service': '//127.0.0.1:1521/FREEPDB1',
    'database': 'FREE',
    'pdb': 'FREEPDB1',
    'ords': 'http://127.0.0.1:8080/ords/',
}
SCHEMA = 'E29_QUALIFIED'
APP = 829003
READY = 'FRESH_TRAINING_TARGET_PREPARED'
REMOVED = f'TUTORIAL_TARGET_REMOVED {SCHEMA} {APP}'
OWNER_PREFIX = 'E29_OWNER_ID='


def pdb_script(path, marker=None):
    """Run the shared SQL in the PDB selected by the SQLcl connection."""
    sql = path.read_text().replace('alter session set container=FREEPDB1;\n', '')
    sql = sql.removesuffix('exit success\n')
    if marker:
        sql = sql.removesuffix(f'prompt {marker}\n')
    return sql


def prepare(work, target):
    private = work / 'private'
    marker = private / f'{SCHEMA}.owned'
    sqlcl_home = private / 'sqlcl'
    if any(path.is_symlink() for path in (private, marker, sqlcl_home)):
        raise SystemExit('Choose an exercise folder with a private SQLcl directory')
    if marker.exists():
        raise SystemExit('This exercise already has a target. Use its saved connection or run Cleanup before retrying.')

    toolchain = qualified_sqlcl(from_path=True)
    admin = administrator()
    check_apex(toolchain, target, admin)
    print('APEX_TRAINING_LAB_READY')
    account = {'user': SCHEMA, 'password': 'Aa1_' + secrets.token_hex(18)}
    sqlcl_home.mkdir(parents=True, mode=0o700, exist_ok=True)
    sql = pdb_script(ROOT / 'progress/E.29/tests/create-training-target.sql', READY)
    definitions = (
        f'set define on\ndefine e29_schema = {SCHEMA}\ndefine e29_app = {APP}\n'
        f'define e29_password = {account["password"]}\n'
    )
    owner_query = (
        f"\nselect '{OWNER_PREFIX}' || user_id from dba_users where username = '{SCHEMA}';\n"
    )
    output = run_sql(toolchain, target, admin, definitions + sql + owner_query, READY,
                     sysdba=True, redact=(account['password'],))
    ids = [line.strip().removeprefix(OWNER_PREFIX) for line in output.splitlines()
           if line.strip().startswith(OWNER_PREFIX)]
    if len(ids) != 1 or not ids[0].isdigit():
        raise SystemExit('Oracle did not report the exercise schema identity')
    with marker.open('x') as output:
        json.dump({'target': target, 'owner_id': int(ids[0])}, output)
        output.write('\n')
    run_sql(toolchain, target, account, '', 'E29_CONNECTION_SAVED',
            sqlcl_home=sqlcl_home, save_as='e29_target')
    print(f'Saved SQLcl connection e29_target for {SCHEMA}.')


def remove(work, target):
    marker = work / 'private' / f'{SCHEMA}.owned'
    try:
        binding = json.loads(marker.read_text())
        prepared_target, owner_id = binding['target'], binding['owner_id']
        if type(owner_id) is not int or owner_id <= 0:
            raise ValueError('Invalid schema identity')
    except (OSError, ValueError, TypeError, KeyError):
        raise SystemExit('Cannot read the exercise database binding. Keep the exercise folder and inspect its marker.') from None
    if target != prepared_target:
        raise SystemExit('Select the same training database used to create this exercise before running cleanup.')
    sql = pdb_script(ROOT / 'docs/training/scripts/cleanup_target.sql')
    sql = sql.replace("'&1'", f"'{SCHEMA}'").replace('&2', str(APP))
    guard = f"""declare
  matches number;
begin
  select count(*) into matches from dba_users
    where username = '{SCHEMA}' and user_id <> {owner_id};
  if matches <> 0 then raise_application_error(-20444, 'The exercise schema has been replaced'); end if;
end;
/
"""
    output = run_sql(qualified_sqlcl(from_path=True), target, administrator(), guard + sql,
                     'E29_CLEANUP_COMPLETE', sysdba=True)
    if REMOVED not in output.splitlines():
        raise SystemExit('Oracle did not confirm removal of the exercise target')
    print(REMOVED)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare', 'remove'))
    parser.add_argument('work', type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    target = configured_target() or LOCAL_TARGET
    if args.action == 'prepare':
        print(f'Oracle service: {target["service"]}')
        prepare(args.work, target)
        print(f'APEX app after deployment: {target["ords"]}f?p={APP}:1')
    else:
        remove(args.work, target)


if __name__ == '__main__':
    main()
