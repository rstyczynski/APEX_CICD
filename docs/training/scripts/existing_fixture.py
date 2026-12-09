"""Replay a Foundation SQL fixture as a disposable schema in the selected PDB."""

import argparse
from pathlib import Path
import secrets

from existing_target import administrator, configured_target, qualified_sqlcl, run_sql


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository', type=Path)
    parser.add_argument('--lesson', choices=('e27', 'e28', 'e30'), required=True)
    parser.add_argument('--line', choices=('1', '2'))
    args = parser.parse_args(argv)
    if args.lesson == 'e30' and args.line is None:
        parser.error('Select the E.30 receiving version with --line 1 or --line 2')
    target = configured_target()
    if target is None:
        parser.error('Select the existing database with APEX_TRAINING_TARGET')
    repo = args.repository.resolve()
    scripts = ['sql/install.sql', 'tests/common.sql', 'tests/contract.sql']
    if args.lesson != 'e27':
        scripts.append('tests/transfer.sql')
    for path in scripts:
        if not (repo / path).is_file():
            parser.error(f'Missing fixture script {path} in the selected receiver')
    sql = 'set serveroutput on\n' + ''.join(f'@{path}\n' for path in scripts)
    if args.lesson == 'e27':
        if 'trim(p_name)' in (repo / 'sql/format_message.sql').read_text():
            sql += """begin
  if format_message(' World ') <> 'Hello World'
  then raise_application_error(-20210, 'Whitespace regression'); end if;
end;
/
"""
        if (repo / 'sql/greeting_limit.sql').is_file():
            sql += """begin
  begin
    if format_message(rpad('x',81,'x')) is not null
    then raise_application_error(-20211, 'Long name accepted'); end if;
  exception when others then if sqlcode <> -20106 then raise; end if;
  end;
end;
/
"""
    toolchain = qualified_sqlcl()
    admin = administrator()
    schema = 'FOUNDATION_FIX_' + secrets.token_hex(6).upper()
    password = secrets.token_urlsafe(27)
    run_sql(toolchain, target, admin,
            f'create user {schema} identified by "{password}" quota 20m on users;',
            'TRAINING_FIXTURE_SCHEMA_CREATED', sysdba=True, redact=(password,))
    try:
        run_sql(toolchain, target, admin, f'grant create session, create table, create procedure to {schema};',
                'TRAINING_FIXTURE_GRANTS_READY', sysdba=True)
        output = run_sql(toolchain, target, {'user': schema, 'password': password}, sql,
                         'TRAINING_FIXTURE_COMPLETE', cwd=repo)
        if args.lesson != 'e27' and 'TRANSFER_PASS' not in output.split():
            raise SystemExit('Receiving fixture did not report TRANSFER_PASS')
        if args.lesson == 'e30' and args.line == '2' and 'LINE_2_PASS' not in output.split():
            raise SystemExit('Receiving fixture did not report LINE_2_PASS')
        print(output.strip())
    finally:
        run_sql(toolchain, target, admin, f'drop user {schema} cascade;',
                'TRAINING_FIXTURE_SCHEMA_REMOVED', sysdba=True)
        print('TRAINING_FIXTURE_SCHEMA_REMOVED')


if __name__ == '__main__':
    main()
