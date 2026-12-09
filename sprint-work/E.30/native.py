"""One visible SQLcl invocation with transient credentials, version preflight and logs.

This does not sequence a release or deploy pipeline. Each invocation gets its SQL
from the caller; native PROJECT owns all source/distribution/deployment behavior.
"""
import argparse,json,os,re,subprocess,tempfile
from pathlib import Path
from assert_native import check
ROOT=Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip())
TOOLS = Path(os.environ.get('E29_PREPARED_TOOLS', str(ROOT/'.local-apex/tools'))).resolve()
TOOL=TOOLS/'sqlcl-25.4.1.022.0618/sqlcl/bin/sql'
ENV=os.environ.copy();ENV['JAVA_HOME']=str(TOOLS/'jdk-21.0.12.1+1/Contents/Home');ENV.pop('JAVA_TOOL_OPTIONS',None)
def invoke(directory,sql,log,role='author',arguments=()):
 cfg=Path(directory)/'.dbtools/project.config.json'
 try:
  metadata=json.loads(cfg.read_text())
  project_version=metadata['sqlcl']['version']
 except FileNotFoundError as error:
  raise RuntimeError(f'Missing SQLcl project metadata at {cfg}; select the qualified project checkout') from error
 except (OSError,ValueError,TypeError,KeyError) as error:
  raise RuntimeError(f'Cannot read SQLcl project version from {cfg}') from error
 if project_version!='25.4.1.0':
  raise RuntimeError(f'SQLcl metadata mismatch before operation: {cfg} requires {project_version!r}, expected 25.4.1.0')
 version=subprocess.run([str(TOOL),'-version'],env=ENV,text=True,capture_output=True,check=True).stdout
 if '25.4.1.0' not in version or '25.4.1.022.0618' not in version:raise RuntimeError('Unqualified client identity: '+version)
 private=json.loads(Path(os.environ['E29_TRANSIENT_INPUT']).read_text())
 account=private.get(role,{})
 with tempfile.TemporaryDirectory(prefix='e29-native-') as home:
  script=Path(home)/'invoke.sql'
  connect=f'connect {account["user"]}/"{account["password"]}"@//127.0.0.1:1521/FREEPDB1\n' if role!='none' else ''
  script.write_text('set echo off verify off define off\nwhenever sqlerror exit failure rollback\nwhenever oserror exit failure rollback\n'+connect+sql+'\nprompt E29_NATIVE_COMPLETE\nexit success\n');script.chmod(0o600)
  try:
   r=subprocess.run([str(TOOL),'-nohistory','-noupdates','-home',home,'-S','-L','/nolog','@'+str(script),*arguments],cwd=directory,env=ENV,text=True,capture_output=True,timeout=300)
  except subprocess.TimeoutExpired as error:
   def decoded(v):return v.decode(errors='replace') if isinstance(v,bytes) else (v or '')
   captured=decoded(error.stdout)+decoded(error.stderr)
   for value in private.values():
    if isinstance(value,dict) and value.get('password'):captured=captured.replace(value['password'],'[REDACTED transient credential]')
   Path(log).write_text(version+captured+'\nINVOCATION_TIMEOUT_AFTER_300_SECONDS\n')
   raise RuntimeError('SQLcl invocation timed out; partial output retained in '+str(log)) from None
 out=version+r.stdout+r.stderr
 for v in private.values():
  if isinstance(v,dict) and v.get('password'):out=out.replace(v['password'],'[REDACTED transient credential]')
 Path(log).write_text(out)
 check(out)
 if r.returncode or 'E29_NATIVE_COMPLETE' not in out:raise RuntimeError('SQLcl refusal; inspect '+str(log))
 print(out[-6000:])
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('sql',type=Path);p.add_argument('log',type=Path);p.add_argument('--role',default='author');p.add_argument('--sql-argument',action='append',default=[]);a=p.parse_args();invoke(a.directory.resolve(),a.sql.read_text(),a.log.resolve(),a.role,a.sql_argument)
