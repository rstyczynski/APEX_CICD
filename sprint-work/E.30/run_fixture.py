"""Run one real Oracle receiving fixture in an owned temporary schema, then remove it."""
import argparse,subprocess,tempfile,shutil,re,uuid
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('repository',type=Path);p.add_argument('--line',choices=['1','2'],required=True);a=p.parse_args()
root=Path(__file__).resolve().parents[2];schema='E30_RECV_'+a.line;log=root/f'progress/E.30/tests/local-line{a.line}-receiving.log'
with tempfile.TemporaryDirectory(prefix='e30-receiving-') as name:
 d=Path(name)
 for part in ['sql','tests']:shutil.copytree(a.repository/part,d/part)
 f=d/'tests/ci.sql';f.write_text(f.read_text().replace('E27_CI',schema));target='/tmp/e30-receiving-'+a.line+'-'+uuid.uuid4().hex[:8]
 podman=['podman','--connection','apex-cicd']
 subprocess.run([*podman,'exec','apex-db','mkdir',target],check=True,capture_output=True)
 try:
  for part in ('sql','tests'):
   subprocess.run([*podman,'cp',str(d/part),'apex-db:'+target+'/'+part],check=True,capture_output=True)
  result=subprocess.run([*podman,'exec','--user','oracle','apex-db','bash','-lc',f'cd {target} && sqlplus -s / as sysdba @tests/ci.sql'],capture_output=True,text=True)
 finally:
  subprocess.run([*podman,'exec','apex-db','rm','-rf','--',target],check=True,capture_output=True)
 out=result.stdout+result.stderr;log.write_text(out)
 if 'User created.' in out:
  clean=subprocess.run(['podman','--connection','apex-cicd','exec','-i','--user','oracle','apex-db','sqlplus','-s','/','as','sysdba'],input=f'whenever sqlerror exit failure rollback\nalter session set container=FREEPDB1;\ndrop user {schema} cascade;\nexit\n',text=True,capture_output=True)
  log.with_name(log.stem+'-cleanup.log').write_text(clean.stdout+clean.stderr);assert clean.returncode==0
 assert result.returncode==0 and not re.search(r'(?m)^ORA-|^ERROR',out),str(log)
 if a.line=='2':assert 'LINE_2_PASS' in out
 print('PASS: actual Oracle receiving fixture line'+a.line+' and owned-schema cleanup')
