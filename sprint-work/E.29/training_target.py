"""Prepare and clean the E.29 APEX target through its Oracle PDB service."""

import argparse
from functools import partial
from getpass import getpass
import json
import os
from pathlib import Path
import re
import secrets
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'docs/training/scripts'))
from existing_target import (
    IDENTIFIER, administrator, check_apex_with, check_ords, qualified_sqlcl, run_podman_sql, run_sql, validate_endpoints,
    identity_sql,
)


SCHEMA = 'E29_QUALIFIED'
APP = 829003
READY = 'FRESH_TRAINING_TARGET_PREPARED'
OWNER_PREFIX = 'E29_OWNER_ID='
PODMAN_ENDPOINTS = {'service': '//127.0.0.1:1521/FREEPDB1',
                    'ords': 'http://127.0.0.1:8080/ords/'}

def selected_endpoints():
    endpoints = {'service': os.environ.get('E29_DB_CONNECT'), 'ords': os.environ.get('E29_ORDS_URL')}
    if not all(endpoints.values()):
        raise SystemExit('Set E29_DB_CONNECT and E29_ORDS_URL as shown in Select the database')
    validate_endpoints(endpoints)
    return endpoints


def admin_runner(toolchain, endpoints, get_admin=administrator):
    route = os.environ.get('E29_DB_ROUTE', '')
    if route not in ('', 'existing'):
        raise SystemExit('Set E29_DB_ROUTE=existing for your own PDB, or unset it for local Podman')
    if get_admin is administrator and not route and endpoints == PODMAN_ENDPOINTS:
        return run_podman_sql
    return partial(run_sql, toolchain, endpoints, get_admin(), sysdba=True, verify_identity=False)


def identify_pdb(execute, endpoints):
    sql = """select 'E29_PDB=' || upper(sys_context('USERENV','DB_UNIQUE_NAME')) || ':' ||
  upper(sys_context('USERENV','CON_NAME')) from dual
  where to_number(sys_context('USERENV','CON_ID')) > 2
    and sys_context('USERENV','SESSION_USER') = 'SYS';"""
    output = execute(sql, 'E29_IDENTITY_READ')
    identities = re.findall(rf'^\s*E29_PDB=({IDENTIFIER}):({IDENTIFIER})\s*$', output, re.M)
    if len(identities) != 1:
        raise SystemExit('The Oracle service must connect SYS to a training PDB')
    database, pdb = identities[0]
    return {**endpoints, 'database': database, 'pdb': pdb}


def pdb_script(path, marker=None):
    """Run the shared SQL in the PDB selected by the SQLcl connection."""
    sql = path.read_text().replace('alter session set container=FREEPDB1;\n', '')
    sql = sql.removesuffix('exit success\n')
    if marker:
        sql = sql.removesuffix(f'prompt {marker}\n')
    return sql


def bound_admin(admin, target):
    def execute(sql, marker, **kwargs):
        return admin(identity_sql(target, 'SYS') + sql, marker, **kwargs)

    return execute


def prepare_workspace(execute, target, local, schema, app):
    check_ords(target)
    sql = f"""set serveroutput on
declare
  matches number;
begin
  select count(*) into matches from apex_release where version_no like '24.2.%';
  if matches <> 1 then raise_application_error(-20441, 'Expected APEX 24.2'); end if;
  select count(*) into matches from dba_tablespaces where tablespace_name = 'USERS';
  if matches <> 1 then raise_application_error(-20443, 'Expected the USERS tablespace'); end if;
  select count(*) into matches from dba_users where username = '{schema}';
  if matches <> 0 then raise_application_error(-20401, 'Training schema already exists'); end if;
  select count(*) into matches from apex_applications where application_id = {app};
  if matches <> 0 then raise_application_error(-20402, 'Training application already exists'); end if;
  select count(*) into matches from apex_workspaces where workspace = 'E1_DEV_C';
  if matches = 0 then dbms_output.put_line('E29_WORKSPACE_MISSING'); end if;
end;
/
"""
    output = execute(sql, 'E29_WORKSPACE_CHECKED')
    if 'E29_WORKSPACE_MISSING' in output.split():
        if local:
            raise SystemExit('Complete the local Podman lab setup to create E1_DEV_C and LAB_USER, then retry.')
        password = getpass('New LAB_USER password from your password manager: ')
        if not re.fullmatch(r'[A-Za-z0-9_#!-]{16,64}', password):
            raise SystemExit('Choose 16–64 characters using letters, digits, or _#!-.')
        if getpass('Confirm the LAB_USER password: ') != password:
            raise SystemExit('Passwords differ. No workspace was created.')
        marker = 'APEX_TRAINING_WORKSPACE_READY'
        sql = pdb_script(ROOT / 'docs/training/scripts/provision-apex-workspace.sql', marker)
        execute(sql.replace('__LAB_PASSWORD__', password), marker, redact=(password,))
    check_apex_with(execute)


def prepare(work, endpoints, schema=SCHEMA, app=APP, *, get_admin=administrator):
    private = work / 'private'
    marker = private / f'{schema}.owned'
    sqlcl_home = private / 'sqlcl'
    if any(path.is_symlink() for path in (private, marker, sqlcl_home)):
        raise SystemExit('Choose an exercise folder with a private SQLcl directory')
    if marker.exists():
        raise SystemExit('This exercise already has a target. Use its saved connection or run Cleanup before retrying.')

    toolchain = qualified_sqlcl(from_path=True)
    admin = admin_runner(toolchain, endpoints, get_admin)
    target = identify_pdb(admin, endpoints)
    execute = bound_admin(admin, target)
    prepare_workspace(execute, target, admin is run_podman_sql, schema, app)
    print('APEX_TRAINING_LAB_READY')
    account = {'user': schema, 'password': 'Aa1_' + secrets.token_hex(18)}
    sqlcl_home.mkdir(parents=True, mode=0o700, exist_ok=True)
    sql = pdb_script(ROOT / 'progress/E.29/tests/create-training-target.sql', READY)
    definitions = (
        f'set define on\ndefine e29_schema = {schema}\ndefine e29_app = {app}\n'
        f'define e29_password = {account["password"]}\n'
    )
    owner_query = (
        f"\nselect '{OWNER_PREFIX}' || user_id from dba_users where username = '{schema}';\n"
    )
    output = execute(definitions + sql + owner_query, READY, redact=(account['password'],))
    ids = [line.strip().removeprefix(OWNER_PREFIX) for line in output.splitlines()
           if line.strip().startswith(OWNER_PREFIX)]
    if len(ids) != 1 or not ids[0].isdigit():
        raise SystemExit('Oracle did not report the exercise schema identity')
    with marker.open('x') as output:
        json.dump({'target': target, 'owner_id': int(ids[0]),
                   'local_podman': admin is run_podman_sql}, output)
        output.write('\n')
    run_sql(toolchain, target, account, '', 'E29_CONNECTION_SAVED',
            sqlcl_home=sqlcl_home, save_as='e29_target')
    print(f'Saved SQLcl connection e29_target for {schema}.')


def remove(work, endpoints, schema=SCHEMA, app=APP, *, get_admin=administrator):
    marker = work / 'private' / f'{schema}.owned'
    try:
        binding = json.loads(marker.read_text())
        target, owner_id = binding['target'], binding['owner_id']
        if type(owner_id) is not int or owner_id <= 0:
            raise ValueError('Invalid schema identity')
        for key in ('database', 'pdb'):
            if not isinstance(target[key], str) or not re.fullmatch(IDENTIFIER, target[key]):
                raise ValueError('Invalid PDB identity')
        prepared_endpoints = {key: target[key] for key in ('service', 'ords')}
    except (OSError, ValueError, TypeError, KeyError):
        raise SystemExit('Cannot read the exercise database binding. Keep the exercise folder and inspect its marker.') from None
    if endpoints != prepared_endpoints:
        raise SystemExit('Select the same training database used to create this exercise before running cleanup.')
    sql = pdb_script(ROOT / 'docs/training/scripts/cleanup_target.sql')
    sql = sql.replace("'&1'", f"'{schema}'").replace('&2', str(app))
    guard = f"""declare
  matches number;
begin
  select count(*) into matches from dba_users
    where username = '{schema}' and user_id <> {owner_id};
  if matches <> 0 then raise_application_error(-20444, 'The exercise schema has been replaced'); end if;
end;
/
"""
    local_podman = get_admin is administrator and not os.environ.get('E29_DB_ROUTE') and endpoints == PODMAN_ENDPOINTS
    if 'local_podman' in binding and binding['local_podman'] is not local_podman:
        raise SystemExit('Use the same database route that created this exercise before running cleanup.')
    admin = admin_runner(qualified_sqlcl(from_path=True), endpoints, get_admin)
    output = bound_admin(admin, target)(guard + sql, 'E29_CLEANUP_COMPLETE')
    removed = f'TUTORIAL_TARGET_REMOVED {schema} {app}'
    if removed not in output.splitlines():
        raise SystemExit('Oracle did not confirm removal of the exercise target')
    print(removed)


def main(schema=SCHEMA, app=APP, *, get_admin=administrator):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare', 'remove'))
    parser.add_argument('work', type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    endpoints = selected_endpoints()
    if args.action == 'prepare':
        print(f'Oracle service: {endpoints["service"]}')
        prepare(args.work, endpoints, schema, app, get_admin=get_admin)
        print(f'APEX app after deployment: {endpoints["ords"]}f?p={app}:1')
    else:
        remove(args.work, endpoints, schema, app, get_admin=get_admin)


if __name__ == '__main__':
    main()
