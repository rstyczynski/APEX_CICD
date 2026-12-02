"""Provision one isolated target mapping; native PROJECT still owns deployment."""
from pathlib import Path
import subprocess,os,secrets,re,sys
ROOT=Path(__file__).resolve().parents[2]
def main():
 pw='Aa1_'+secrets.token_hex(18);ui=Path('/private/tmp/e24-ui-password').read_text()
 reset="""declare n number; begin select count(*) into n from apex_applications where workspace='E24_TARGET_APP';if n<>0 then raise_application_error(-20001,'Refuse reset of target with application');end if;apex_instance_admin.remove_workspace(p_workspace=>'E24_TARGET_APP',p_drop_users=>'Y',p_drop_tablespaces=>'N');end;
/
""" if sys.argv[1:]==['--reset'] else ''
 q=f'''set echo off verify off define off
whenever sqlerror exit failure rollback
alter session set container=E24PDB;
{reset}create user E24_TARGET identified by "{pw}" default tablespace e24_data quota unlimited on e24_data;
grant create session,create table,create procedure,create view,create trigger,create synonym,create sequence to E24_TARGET;
grant execute on sys.dbms_crypto to E24_TARGET;
begin apex_instance_admin.add_workspace(p_workspace_id=>8242400000000001,p_workspace=>'E24_TARGET_APP',p_primary_schema=>'E24_TARGET');end;
/
begin apex_util.set_security_group_id(apex_util.find_security_group_id('E24_TARGET_APP'));apex_util.create_user(p_user_name=>'E24_USER',p_web_password=>'{ui}',p_developer_privs=>'ADMIN:CREATE:DATA_LOADER:EDIT:HELP:MONITOR:SQL',p_change_password_on_first_use=>'N');end;
/
exit
'''
 cmd=['podman','--connection','apex-cicd','exec','-i','--user','oracle','apex-db','bash','-lc','sqlplus -s / as sysdba'];r=subprocess.run(cmd,input=q,text=True,capture_output=True,timeout=45)
 scrub=lambda v:v.replace(pw,'[REDACTED generated target password]').replace(ui,'[REDACTED synthetic workspace password]')
 (ROOT/('progress/E.24/tests/isolated-target-reset.log' if reset else 'progress/E.24/tests/isolated-target-prepare.log')).write_text(scrub(q+'\n'+r.stdout+r.stderr))
 if r.returncode or re.search(r'^\s*(ORA-|PLS-|SP2-)',r.stdout,re.M):raise RuntimeError(scrub(r.stdout+r.stderr))
 env=os.environ.copy();env['JAVA_HOME']=str(ROOT/'.local-apex/tools/jdk-21.0.12.1+1/Contents/Home');env.pop('JAVA_TOOL_OPTIONS',None)
 sql=ROOT/'.local-apex/tools/sqlcl-26.3.2.330.1443/sqlcl/bin/sql'
 q=f'set echo off verify off\nwhenever sqlerror exit failure\nconnect -save e24-target -savepwd -replace E24_TARGET/"{pw}"@//127.0.0.1:1521/E24PDB\nselect user,sys_context(\'USERENV\',\'CON_NAME\') from dual;\nexit\n'
 r=subprocess.run([str(sql),'-nohistory','-noupdates','-home','/private/tmp/e24-sqlcl-home','-S','/nolog'],input=q,text=True,capture_output=True,env=env,timeout=45)
 (ROOT/('progress/E.24/tests/native-target-profile-reset.log' if reset else 'progress/E.24/tests/native-target-profile.log')).write_text(scrub(r.stdout+r.stderr));print(scrub(r.stdout+r.stderr))
 if r.returncode or 'E24_TARGET' not in r.stdout or 'E24PDB' not in r.stdout:raise RuntimeError('Target profile not verified')
 Path('/private/tmp/e24-target.properties').write_text('parameter.e24_owner=e24_target\nparameter.apex.e24-qualify.schema=E24_TARGET\nparameter.apex.e24-qualify.workspace=E24_TARGET_APP\nparameter.apex.e24-qualify.appId=812103\nparameter.apex.e24-qualify.alias=E24-QUALIFY\n')
 print('Created isolated target and explicit private native mapping outside checkout')
if __name__=='__main__':main()
