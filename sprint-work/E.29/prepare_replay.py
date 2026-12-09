"""Provision one empty Oracle/APEX training target and write its private role input."""

import argparse
import json
import os
from pathlib import Path
import re
import secrets
import subprocess


PROFILES = {
    'e29-migration': ('target', 'E29_QUALIFIED', 829003),
    'e29-browser': ('visual_target', 'E29_VISUAL', 829004),
    'e30-patch': ('e30_patch', 'E30_PATCH', 830001),
    'e30-migration': ('e30_migration', 'E30_MIGRATION', 830002),
}


def provision(connection, container, workspace, schema, app_id, password):
    """Use SYSDBA only for guarded platform provisioning on the named lab."""
    statement = f"""set echo off verify off heading off feedback off
whenever sqlerror exit failure rollback
alter session set container=FREEPDB1;
declare
    matches number;
begin
    select count(*) into matches from dba_users where username = '{schema}';
    if matches <> 0 then raise_application_error(-20401, 'Training schema already exists'); end if;
    select count(*) into matches from apex_applications where application_id = {app_id};
    if matches <> 0 then raise_application_error(-20402, 'Training application already exists'); end if;
    select count(*) into matches from apex_workspaces where workspace = '{workspace}';
    if matches <> 1 then raise_application_error(-20403, 'Expected training workspace unavailable'); end if;
end;
/
create user {schema} identified by "{password}" quota 200m on users;
grant create session, create table, create view, create sequence, create procedure,
      create trigger, create type, create synonym to {schema};
grant execute on sys.dbms_lock to {schema};
begin apex_instance_admin.add_schema(p_workspace => '{workspace}', p_schema => '{schema}'); end;
/
prompt FRESH_TRAINING_TARGET_PREPARED
exit
"""
    result = subprocess.run(
        ['podman', '--connection', connection, 'exec', '-i', '--user', 'oracle',
         container, 'sqlplus', '-s', '/', 'as', 'sysdba'],
        input=statement, text=True, capture_output=True, timeout=60, check=False,
    )
    output = (result.stdout + result.stderr).replace(password, '[redacted]')
    if result.returncode or 'FRESH_TRAINING_TARGET_PREPARED' not in output:
        raise SystemExit(output.strip() or 'Oracle refused training target preparation')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profile', choices=PROFILES)
    parser.add_argument('--connection', default='apex-cicd')
    parser.add_argument('--container', default='apex-db')
    parser.add_argument('--schema')
    parser.add_argument('--app-id', type=int)
    args = parser.parse_args()
    role, default_schema, default_app = PROFILES[args.profile]
    schema = default_schema if args.schema is None else args.schema
    app_id = default_app if args.app_id is None else args.app_id
    workspace = 'E1_DEV_C'
    if not re.fullmatch(r'[A-Z][A-Z0-9_]{0,29}', schema) or app_id <= 0:
        parser.error('Use an uppercase Oracle schema name and a positive application ID')
    root = Path(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip())
    if not os.environ.get('E29_TRANSIENT_INPUT'):
        parser.error('Set E29_TRANSIENT_INPUT to a new private file outside the checkout')
    private = Path(os.environ['E29_TRANSIENT_INPUT']).resolve()
    if private.is_relative_to(root) or not private.parent.is_dir():
        parser.error('Choose an existing private directory outside the checkout')

    password = secrets.token_urlsafe(27)
    # Reserve the private output before provisioning so retries cannot overwrite a role file.
    descriptor = os.open(private, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        with os.fdopen(descriptor, 'w') as handle:
            provision(args.connection, args.container, workspace, schema, app_id, password)
            json.dump({role: {'user': schema, 'password': password}}, handle)
            handle.write('\n')
    except BaseException:
        private.unlink(missing_ok=True)
        raise
    print(f'Prepared {schema} for app {app_id} in {workspace}; use role {role}.')


if __name__ == '__main__':
    main()
