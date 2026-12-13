"""Prepare and clean the E.29 APEX target through its Oracle PDB service."""

import argparse
from functools import cache, partial
from getpass import getpass
import json
import os
from pathlib import Path
import re
import secrets
import shutil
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
SLOT_BASE = 829100
SLOT_LAST = 829199
PODMAN_ENDPOINTS = {'service': '//127.0.0.1:1521/FREEPDB1',
                    'ords': 'http://127.0.0.1:8080/ords/'}

def selected_endpoints():
    endpoints = {'service': os.environ.get('E29_DB_CONNECT'), 'ords': os.environ.get('E29_ORDS_URL')}
    if not all(endpoints.values()):
        raise SystemExit('Set E29_DB_CONNECT and E29_ORDS_URL as shown in Select the database')
    validate_endpoints(endpoints)
    return endpoints


def uses_local_podman(endpoints, get_admin):
    return get_admin is administrator and not os.environ.get('E29_DB_ROUTE') and endpoints == PODMAN_ENDPOINTS


def admin_runner(toolchain, endpoints, get_admin=administrator):
    route = os.environ.get('E29_DB_ROUTE', '')
    if route not in ('', 'existing'):
        raise SystemExit('Set E29_DB_ROUTE=existing for your own PDB, or unset it for local Podman')
    if uses_local_podman(endpoints, get_admin):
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


def select_slot(execute):
    output = execute(f"""select 'E29_SLOT=' || app_id from (
  select app_id from (
    select {SLOT_BASE} + level - 1 app_id from dual connect by level <= {SLOT_LAST - SLOT_BASE + 1}
  ) slots
  where not exists (select 1 from dba_users where username = 'E29_RUN_' || slots.app_id)
    and not exists (select 1 from apex_applications where application_id = slots.app_id)
  order by dbms_random.value
) where rownum = 1;
""", 'E29_SLOT_SELECTED')
    matches = re.findall(r'^\s*E29_SLOT=(\d+)\s*$', output, re.M)
    if len(matches) != 1 or not SLOT_BASE <= int(matches[0]) <= SLOT_LAST:
        raise SystemExit('No E.29 exercise app IDs are free in this PDB. Clean up a finished exercise and retry.')
    app = int(matches[0])
    return f'E29_RUN_{app}', app


def prepare(work, endpoints, schema=SCHEMA, app=APP, *, get_admin=administrator, allocate=False):
    private = work / 'private'
    marker = private / f'{schema}.owned'
    sqlcl_home = private / 'sqlcl'
    if any(path.is_symlink() for path in (private, marker, sqlcl_home)):
        raise SystemExit('Choose an exercise folder with a private SQLcl directory')
    if marker.exists():
        raise SystemExit('This exercise already has a target. Use its saved connection or run Cleanup before retrying.')
    if allocate and any((private / name).exists() or (private / name).is_symlink()
                        for name in ('e29-mapping.properties', 'e29-app-url')):
        raise SystemExit('This exercise folder contains an earlier mapping. Run Cleanup before retrying.')

    toolchain = qualified_sqlcl(from_path=True)
    admin = admin_runner(toolchain, endpoints, get_admin)
    target = identify_pdb(admin, endpoints)
    execute = bound_admin(admin, target)
    if allocate:
        schema, app = select_slot(execute)
    prepare_workspace(execute, target, admin is run_podman_sql, schema, app)
    print('APEX_TRAINING_LAB_READY')
    account = {'user': schema, 'password': 'Aa1_' + secrets.token_hex(18)}
    sqlcl_home.mkdir(parents=True, mode=0o700, exist_ok=True)
    sql = pdb_script(ROOT / 'progress/E.29/tests/create-training-target.sql', READY)
    definitions = (
        f'set define on\ndefine e29_schema = {schema}\ndefine e29_app = {app}\n'
        f'define e29_password = {account["password"]}\n'
    )
    def record_owner(output):
        ids = re.findall(rf'^\s*{OWNER_PREFIX}(\d+)\s*$', output, re.M)
        if len(ids) != 1:
            return False
        with marker.open('x') as owned:
            json.dump({'target': target, 'owner_id': int(ids[0]),
                       'local_podman': admin is run_podman_sql, 'schema': schema, 'app': app}, owned)
            owned.write('\n')
        return True

    try:
        output = execute(definitions + sql, READY, redact=(account['password'],))
    except SystemExit as error:
        record_owner(str(error))
        raise
    if not record_owner(output):
        raise SystemExit('Oracle did not report the exercise schema identity')
    run_sql(toolchain, target, account, '', 'E29_CONNECTION_SAVED',
            sqlcl_home=sqlcl_home, save_as='e29_target')
    if allocate:
        mapping = private / 'e29-mapping.properties'
        with mapping.open('x') as output:
            output.write(
                f'apex.829001.schema:{schema}\napex.829001.workspace:E1_DEV_C\n'
                f'apex.829001.appId:{app}\napex.829001.alias:E29-RUN-{app}\n'
            )
        with (private / 'e29-app-url').open('x') as output:
            output.write(f'{target["ords"]}f?p={app}:1\n')
    print(f'Saved SQLcl connection e29_target for {schema}.')
    return app


def remove(work, endpoints, schema=SCHEMA, app=APP, *, get_admin=administrator):
    marker = work / 'private' / f'{schema}.owned'
    try:
        binding = json.loads(marker.read_text())
        target, owner_id = binding['target'], binding['owner_id']
        if (schema, app) == (SCHEMA, APP) and binding.get('schema', SCHEMA) != SCHEMA:
            schema, app = binding['schema'], binding['app']
            if type(app) is not int or not SLOT_BASE <= app <= SLOT_LAST or schema != f'E29_RUN_{app}':
                raise ValueError('Invalid E.29 exercise slot')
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
    local_podman = uses_local_podman(endpoints, get_admin)
    if 'local_podman' in binding and binding['local_podman'] is not local_podman:
        raise SystemExit('Use the same database route that created this exercise before running cleanup.')
    admin = admin_runner(qualified_sqlcl(from_path=True), endpoints, get_admin)
    output = bound_admin(admin, target)(guard + sql, 'E29_CLEANUP_COMPLETE')
    removed = f'TUTORIAL_TARGET_REMOVED {schema} {app}'
    if removed not in output.splitlines():
        raise SystemExit('Oracle did not confirm removal of the exercise target')
    print(removed)


def start(work, endpoints):
    """Start an empty exercise, recovering the target owned by this folder."""
    private = work / 'private'
    binding = private / f'{SCHEMA}.owned'
    sqlcl_home = private / 'sqlcl'
    generated = (private / 'e29-mapping.properties', private / 'e29-app-url')
    if any(path.is_symlink() for path in (private, binding, sqlcl_home, *generated)):
        raise SystemExit('Refusing to restart through a symlink in the private exercise paths.')
    get_admin = administrator if uses_local_podman(endpoints, administrator) else cache(administrator)
    def reset():
        check_ords(endpoints)
        print('Resetting the training target owned by this exercise folder.')
        remove(work, endpoints, get_admin=get_admin)
        if sqlcl_home.exists():
            shutil.rmtree(sqlcl_home)
        for path in generated:
            path.unlink(missing_ok=True)
        binding.unlink()

    if binding.exists():
        reset()
    try:
        return prepare(work, endpoints, get_admin=get_admin, allocate=True)
    except SystemExit:
        if not binding.exists():
            raise
        print('Training setup stopped after creating the schema. Cleaning up and retrying once.', file=sys.stderr)
        reset()
    return prepare(work, endpoints, get_admin=get_admin, allocate=True)



def main(schema=SCHEMA, app=APP, *, get_admin=administrator):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare', 'remove', 'start'))
    parser.add_argument('work', type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    endpoints = selected_endpoints()
    if args.action in ('prepare', 'start'):
        print(f'Oracle service: {endpoints["service"]}')
        if args.action == 'start':
            if (schema, app) != (SCHEMA, APP):
                parser.error('Automatic restart is available for E.29 only')
            app = start(args.work, endpoints)
        else:
            app = prepare(args.work, endpoints, schema, app, get_admin=get_admin,
                          allocate=(schema, app) == (SCHEMA, APP))
        print(f'APEX app after deployment: {endpoints["ords"]}f?p={app}:1')
    else:
        remove(args.work, endpoints, schema, app, get_admin=get_admin)


if __name__ == '__main__':
    main()
