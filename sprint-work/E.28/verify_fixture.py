"""Run exact receiving SQL in a fresh schema; always clean owned state."""
import re,subprocess,sys,time
from pathlib import Path
repo=Path(sys.argv[1]).resolve(); label=sys.argv[2]
schema='E28_'+str(time.time_ns()); remote='/tmp/'+schema.lower()
base=['podman','--connection','apex-cicd']; logs=Path('progress/E.28/tests');logs.mkdir(exist_ok=True)
def sql(body):
 return subprocess.run(base+['exec','-i','--user','oracle','apex-db','bash','-lc','sqlplus -s / as sysdba'],input='whenever sqlerror exit failure rollback\nwhenever oserror exit failure rollback\nset serveroutput on\nalter session set container=FREEPDB1;\nset serveroutput on\n'+body+'\nexit\n',text=True,capture_output=True,timeout=120)
try:
 subprocess.run(base+['exec','apex-db','mkdir','-p',remote],check=True,capture_output=True)
 for name in ['sql','tests']:subprocess.run(base+['cp',str(repo/name),'apex-db:'+remote+'/'+name],check=True,capture_output=True)
 body=f'create user {schema} no authentication quota 20m on users;\nalter session set current_schema={schema};\n'
 body+='\n'.join('@'+remote+'/'+x for x in ['sql/install.sql','tests/common.sql','tests/contract.sql','tests/transfer.sql'])+'\nprompt E28_COMPLETE\n'
 result=sql(body); out=result.stdout+result.stderr
 (logs/(label+'.log')).write_text(out);(logs/(label+'.sql')).write_text(body)
 print(out)
 assert result.returncode==0 and 'E28_COMPLETE' in out and 'TRANSFER_PASS' in out and not re.search(r'(?m)^\s*(ORA-|PLS-|SP2-|Warning:)',out)
finally:
 cleanup=sql(f'drop user {schema} cascade;');(logs/(label+'-cleanup.log')).write_text(cleanup.stdout+cleanup.stderr)
 subprocess.run(base+['exec','apex-db','rm','-rf',remote],check=True,capture_output=True)
 assert cleanup.returncode==0,'owned schema cleanup failed'
