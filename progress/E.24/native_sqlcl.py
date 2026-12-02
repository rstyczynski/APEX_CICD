"""One visible SQLcl invocation; no lifecycle orchestration or acceptance authority."""
import argparse,json,os,re,subprocess,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def run(body,cwd,log,connection=None,build='26.3.2.330.1443'):
 exe=ROOT/'.local-apex/tools'/('sqlcl-'+build)/'sqlcl/bin/sql'
 env=os.environ.copy();env['JAVA_HOME']=str(ROOT/'.local-apex/tools/jdk-21.0.12.1+1/Contents/Home');env.pop('JAVA_TOOL_OPTIONS',None)
 actual=subprocess.check_output([str(exe),'-version'],env=env,text=True).strip()
 cfg=Path(cwd)/'.dbtools/project.config.json'
 if re.search(r'project\s+(export|stage|verify|release|gen-artifact|deploy)\b',body,re.I):
  if not cfg.exists():raise ValueError('Missing project metadata')
  expected=json.loads(cfg.read_text())['sqlcl']['version']
  if 'Release '+expected+' ' not in actual or 'Build: '+build not in actual:raise ValueError('SQLcl/project release or build mismatch before lifecycle command')
 prefix='set echo off verify off define off\nwhenever sqlerror exit failure rollback\nwhenever oserror exit failure rollback\n'
 if connection:prefix+='connect -name '+connection+'\n'
 args=[str(exe),'-nohistory','-noupdates','-home',os.environ.get('E24_CONNECTIONS','/private/tmp/e24-sqlcl-home'),'-S','/nolog']
 r=subprocess.run(args,input=prefix+body+'\nexit\n',cwd=cwd,env=env,text=True,capture_output=True,timeout=240)
 output=re.sub(r'\x1b\[[0-9;]*m','',r.stdout+r.stderr)
 text=actual+'\nInput (saved profile outside checkout):\n'+body+'\nOutput:\n'+output
 Path(log).write_text(text);print(output)
 # Reuse the E.19 output guard with E.24 observed native APEXlang diagnostic additions.
 with tempfile.NamedTemporaryFile(mode='w',suffix='.log') as f:
  f.write(output);f.flush();guard_env=env|{'INPUT_LOG':f.name}
  checked=subprocess.run(['node',str(ROOT/'progress/E.24/validation-source/support/checks.cjs'),'output'],env=guard_env,text=True,capture_output=True,timeout=20)
 return r.returncode or checked.returncode
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('log');p.add_argument('--cwd',default=str(ROOT/'sprint-work/E.24'));p.add_argument('--connection');p.add_argument('--build',default='26.3.2.330.1443');a=p.parse_args()
 raise SystemExit(run(Path(a.input).read_text(),a.cwd,a.log,a.connection,a.build))
