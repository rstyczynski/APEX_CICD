"""Execute released SQLPlus installers and assertions in a fresh owned lab schema."""
import sys,subprocess,re,json,time
from pathlib import Path
repo=Path(sys.argv[1]).resolve();label=sys.argv[2]
schema='E27_'+re.sub('[^A-Z0-9_]', '_', label.upper())+'_'+str(time.time_ns())[-9:]
container_path='/tmp/'+schema.lower()
base=['podman','--connection','apex-cicd']
subprocess.run(base+['exec','apex-db','mkdir','-p',container_path],check=True,timeout=30)
for name in ['sql','tests']:
 subprocess.run(base+['cp',str(repo/name),'apex-db:'+container_path+'/'+name],check=True,timeout=30)
body=f'create user {schema} no authentication quota 20m on users;\nalter session set current_schema={schema};\nset serveroutput on\n'
body+='\n'.join('@'+container_path+'/'+s for s in ['sql/install.sql','tests/common.sql','tests/contract.sql'])+'\n'
if 'trim(p_name)' in (repo/'sql/format_message.sql').read_text():
 body+="begin if format_message(' World ')<>'Hello World' then raise_application_error(-20210,'whitespace regression'); end if; end;\n/\n"
if (repo/'sql/greeting_limit.sql').exists():
 body+="begin begin if format_message(rpad('x',81,'x')) is not null then raise_application_error(-20211,'long name accepted'); end if; exception when others then if sqlcode<>-20106 then raise; end if; end; end;\n/\n"
prefix='whenever sqlerror exit failure rollback\nwhenever oserror exit failure rollback\nset serveroutput on\nalter session set container=FREEPDB1;\n'
r=subprocess.run(base+['exec','-i','--user','oracle','apex-db','bash','-lc','sqlplus -s / as sysdba'],input=prefix+body+'\nprompt E27_COMPLETE\nexit\n',text=True,capture_output=True,timeout=90)
out=r.stdout+r.stderr;d=Path('progress/E.27/tests');d.mkdir(exist_ok=True);(d/(label+'.log')).write_text(out);(d/(label+'.sql')).write_text(prefix+body)
print(out[-1000:]);assert r.returncode==0 and 'E27_COMPLETE' in out and not re.search(r'(?m)^\s*(ORA-|PLS-|SP2-|Warning:)',out)
(d/(label+'.json')).write_text(json.dumps({'schema':schema,'source':str(repo),'exit':r.returncode,'line':(repo/'LINE').read_text().strip(),'container_sql':container_path},indent=2)+'\n')
