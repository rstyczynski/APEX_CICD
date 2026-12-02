"""Create isolated experiment users/workspace and native profiles, never export or deploy."""
from pathlib import Path
import os,subprocess,secrets,re
ROOT=Path(__file__).resolve().parents[2]
def main():
 owner='Aa1_'+secrets.token_hex(18);admin='Aa1_'+secrets.token_hex(18);ui='Aa1_'+secrets.token_hex(12)
 body=f'''whenever sqlerror exit failure rollback
set echo off verify off define off
alter session set container=E24PDB;
declare n number; begin select count(*) into n from dba_registry where comp_id='APEX' and version='26.2.0' and status='VALID'; if n<>1 then raise_application_error(-20001,'APEX prerequisite is not valid');end if;end;
/
create tablespace e24_data datafile '/opt/oracle/oradata/FREE/E24PDB/e24_data01.dbf' size 128m autoextend on next 16m maxsize 2g;
create user E24_OWNER identified by "{owner}" default tablespace e24_data quota unlimited on e24_data;
grant create session,create table,create procedure,create view,create trigger,create synonym,create sequence to E24_OWNER;
begin apex_instance_admin.add_workspace(p_workspace_id=>8242400000000000,p_workspace=>'E24_APP',p_primary_schema=>'E24_OWNER');end;
/
create user E24_ORDS_INSTALL identified by "{admin}" default tablespace e24_data quota unlimited on e24_data;
grant dba to E24_ORDS_INSTALL;
grant sysdba to E24_ORDS_INSTALL;
begin apex_util.set_security_group_id(apex_util.find_security_group_id('E24_APP'));apex_util.create_user(p_user_name=>'E24_USER',p_web_password=>'{ui}',p_developer_privs=>'ADMIN:CREATE:DATA_LOADER:EDIT:HELP:MONITOR:SQL',p_change_password_on_first_use=>'N');end;
/
exit
'''
 cmd=['podman','--connection','apex-cicd','exec','-i','--user','oracle','apex-db','bash','-lc','sqlplus -s / as sysdba']
 r=subprocess.run(cmd,input=body,text=True,capture_output=True,timeout=60)
 scrub=lambda v:v.replace(owner,'[REDACTED generated owner password]').replace(admin,'[REDACTED temporary installer password]').replace(ui,'[REDACTED synthetic workspace user password]')
 (ROOT/'progress/E.24/tests/isolated-owner-prepare.log').write_text(scrub(body+'\n'+r.stdout+r.stderr))
 if r.returncode or re.search(r'^\s*(ORA-|PLS-|SP2-)',r.stdout,re.M):raise RuntimeError(scrub(r.stdout+r.stderr))
 env=os.environ.copy();env['JAVA_HOME']=str(ROOT/'.local-apex/tools/jdk-21.0.12.1+1/Contents/Home');env.pop('JAVA_TOOL_OPTIONS',None)
 sql=ROOT/'.local-apex/tools/sqlcl-26.3.2.330.1443/sqlcl/bin/sql'
 profile=Path('/private/tmp/e24-sqlcl-home');profile.mkdir(mode=0o700,exist_ok=True)
 text=f'set echo off verify off\nwhenever sqlerror exit failure\nconnect -save e24-owner -savepwd -replace E24_OWNER/"{owner}"@//127.0.0.1:1521/E24PDB\nselect user,sys_context(\'USERENV\',\'CON_NAME\') from dual;\nexit\n'
 r=subprocess.run([str(sql),'-nohistory','-noupdates','-home',str(profile),'-S','/nolog'],input=text,text=True,capture_output=True,env=env,timeout=45)
 (ROOT/'progress/E.24/tests/native-owner-profile.log').write_text(scrub(r.stdout+r.stderr));print(scrub(r.stdout+r.stderr))
 if r.returncode or 'E24_OWNER' not in r.stdout or 'E24PDB' not in r.stdout:raise RuntimeError('Native owner profile not verified')
 # Credentials are transient outside checkout; ORDS consumes installer once, then it is dropped.
 for name,value in [('e24-ords-installer-password',admin),('e24-ui-password',ui)]:
  p=Path('/private/tmp')/name
  fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
  with os.fdopen(fd,'w') as f:f.write(value)
 print('Created isolated owner/workspace; verified native profile outside checkout. Passwords redacted.')
if __name__=='__main__':main()
