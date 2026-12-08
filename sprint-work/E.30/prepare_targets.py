"""Prepare two owned E.30 Oracle/APEX labs; keep generated credentials in existing private input."""
import json,secrets,subprocess,os
from pathlib import Path
p=Path(os.environ['E29_TRANSIENT_INPUT']);v=json.loads(p.read_text())
roles={'e30_patch':('E30_PATCH',830001),'e30_migration':('E30_MIGRATION',830002)}
for role,(user,app) in roles.items():
 if role in v:
  print(role+': existing task input preserved; no reprovision');continue
 password=secrets.token_urlsafe(30)
 sql=f'''set echo off verify off
whenever sqlerror exit failure rollback
alter session set container=FREEPDB1;
declare n number;begin
select count(*) into n from dba_users where username='{user}';
if n<>0 then raise_application_error(-20401,'Target schema exists; do not overwrite');end if;
select count(*) into n from apex_applications where application_id={app};
if n<>0 then raise_application_error(-20402,'Target application exists; do not overwrite');end if;
end;
/
create user {user} identified by "{password}" quota 200m on users;
grant create session,create table,create view,create sequence,create procedure,create trigger,create type,create synonym to {user};
grant execute on sys.dbms_lock to {user};
begin apex_instance_admin.add_schema(p_workspace=>'E1_DEV_C',p_schema=>'{user}');end;
/
prompt E30_OWNED_TARGET_PREPARED
exit
'''
 r=subprocess.run(['podman','--connection','apex-cicd','exec','-i','--user','oracle','apex-db','sqlplus','-s','/','as','sysdba'],input=sql,text=True,capture_output=True)
 out=(r.stdout+r.stderr).replace(password,'[REDACTED generated credential]')
 Path(f'progress/E.30/tests/prepare-{role}.log').write_text(out)
 if r.returncode or 'E30_OWNED_TARGET_PREPARED' not in out:raise RuntimeError('Target preparation refused; see redacted log')
 v[role]={'user':user,'password':password};p.write_text(json.dumps(v));p.chmod(0o600)
 print(role+': owned isolated target prepared')
