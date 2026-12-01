"""Bounded prepared-fixture adapter: one native SQL invocation per call, no lifecycle orchestration."""
import json,os,re,secrets,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
STATE=Path(tempfile.gettempdir())/'apex-e20-runtime.json'
SQL=ROOT/'.local-apex/tools/sqlcl-25.4.1.022.0618/sqlcl/bin/sql'
JAVA=ROOT/'.local-apex/tools/jdk-21.0.12.1+1/Contents/Home'
RESULT=ROOT/'progress/E.20/tests'

def run(cmd,body=None,cwd=None):
 p=subprocess.run(cmd,input=body,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,cwd=cwd,env={**os.environ,'JAVA_HOME':str(JAVA)},timeout=600)
 return p.returncode,p.stdout

def sys_sql(pdb,body,label):
 code,out=run(['podman','--connection','apex-cicd','exec','-i','apex-db','sqlplus','-s','/ as sysdba'],f'whenever sqlerror exit failure rollback\nset echo off verify off define off\n'+(f'alter session set container={pdb};\n' if pdb else '')+body+'\nexit\n')
 return code,out

def main():
 mode=sys.argv[1]
 if mode=='prepare':
  state=json.loads(STATE.read_text()) if STATE.exists() else {'private':tempfile.mkdtemp(prefix='apex-e20-'),'password':'Aa1_'+secrets.token_hex(18),'runtime_password':'Aa1_'+secrets.token_hex(18)}
  STATE.write_text(json.dumps(state));STATE.chmod(0o600)
  for letter in 'ABCI':
   code,out=sys_sql('',f'alter pluggable database E4{letter} open;',f'open-{letter}')
   # Already open is harmless; no changes to old users or schemas.
   if code and 'ORA-65019' not in out:raise RuntimeError(out)
   code,out=sys_sql('E4'+letter,f'''create user E20_OWNER identified by "{state['password']}" default tablespace E4_DATA quota unlimited on E4_DATA;
grant create session,create table,create view,create procedure,create sequence,create trigger to E20_OWNER;
begin
 apex_instance_admin.add_workspace(p_workspace_id=>8202000000000000,p_workspace=>'E20',p_primary_schema=>'E20_OWNER');
 apex_util.set_workspace(p_workspace=>'E20');
 apex_util.create_user(p_user_name=>'E20_USER',p_web_password=>'{state['runtime_password']}',p_email_address=>'e20@example.invalid',p_change_password_on_first_use=>'N');
 commit;
end;
/''','schema-'+letter)
   out=out.replace(state['password'],'[REDACTED]').replace(state['runtime_password'],'[REDACTED]')
   (RESULT/f'prepare-{letter}.log').write_text(out)
   if code or re.search(r'ORA-\d{5}|PLS-\d{5}',out):raise RuntimeError(out)
  print('PASS new E20_OWNER schemas/workspaces/users in E4A/B/C/I; private state only under OS temporary directory')
 elif mode=='sys':
  state=json.loads(STATE.read_text());pdb,label=sys.argv[2:4]
  code,out=sys_sql(pdb,sys.stdin.read(),label)
  for k in ('password','runtime_password'):out=out.replace(state[k],'[REDACTED]')
  (RESULT/(label+'.log')).write_text(out);print(out)
  if code or re.search(r'ORA-\d{5}|PLS-\d{5}',out):raise SystemExit(1)
 elif mode=='sql':
  letter,label=sys.argv[2:4];state=json.loads(STATE.read_text());cwd=Path.cwd()
  code,version=run([str(SQL),'-version'])
  if code or '25.4.1.022.0618' not in version:raise SystemExit('qualified tool mismatch '+version)
  config=cwd/'.dbtools/project.config.json'
  if config.exists() and json.loads(config.read_text())['sqlcl']['version']!='25.4.1.0':raise SystemExit('project/tool version mismatch before native operation')
  (RESULT/'tool.txt').write_text(version)
  home=Path(state['private'])/('sqlcl-'+letter);home.mkdir(exist_ok=True)
  body=f'whenever sqlerror exit failure rollback\nwhenever oserror exit failure rollback\nset echo off verify off\nconnect E20_OWNER/"{state["password"]}"@//127.0.0.1:1521/E4{letter}\n'+sys.stdin.read()+'\nexit\n'
  code,out=run([str(SQL),'-home',str(home),'-nohistory','-noupdates','-S','-L','/nolog'],body,cwd)
  for k in ('password','runtime_password'):out=out.replace(state[k],'[REDACTED]')
  (RESULT/(label+'.log')).write_text(out);print(out)
  if code or re.search(r'ORA-\d{5}|PLS-\d{5}|SP2-\d+|Errors:\s*[1-9]|Error starting at line',out):raise SystemExit(1)
 else:raise SystemExit('unknown operation')
if __name__=='__main__':main()
