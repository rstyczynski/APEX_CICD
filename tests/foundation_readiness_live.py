"""Real macOS acceptance. Uses native tools, GitHub and an existing owned Oracle stack."""
from pathlib import Path
import datetime as dt
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

from foundation_readiness_assertions import permission_refusal

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('foundation',ROOT/'scripts/foundation.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
STAMP=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
OUT=ROOT/'progress/E.32/tests'/('native-'+STAMP)
OUT.mkdir(parents=True)
PRIVATE=Path.home()/'.config/apex-cicd'/('e32-qualification-'+STAMP)
PRIVATE.mkdir(mode=0o700)
CFG=PRIVATE/'compatible.json';LATEST=PRIVATE/'latest.json';TARGET=PRIVATE/'target.json'
ENV={'HOME':str(Path.home()),'PATH':'/usr/bin:/bin','TERM':'xterm-256color','TMPDIR':'/private/tmp'}
RESULTS=[]

def command(label,args,expected=0,env=None):
 p=subprocess.run(list(map(str,args)),cwd='/private/tmp',env=env or ENV,capture_output=True,text=True,timeout=1800)
 (OUT/(label+'.log')).write_text(p.stdout+p.stderr)
 assert p.returncode==expected,(label,p.returncode,(p.stdout+p.stderr)[-2500:])
 print(label+': expected native exit '+str(expected)+' observed',flush=True)
 return p


def cli(label,args,expected=0,env=None,config=CFG):
 p=command(label,['/bin/bash',ROOT/'scripts/foundation.sh',*args,'--config',config,'--output',OUT/label],expected,env)
 return json.loads((OUT/(label+'.json')).read_text())


def inventory():
 p=subprocess.run(['podman','--connection','apex-cicd','ps','--all','--no-trunc','--format','json'],capture_output=True,text=True,check=True)
 return sorted((c['Id'],tuple(c['Names']),c['State']) for c in json.loads(p.stdout))


def persisted(tools,target):
 existing=f.module_at('acceptance_existing',ROOT/'docs/training/scripts/existing_target.py')
 lab=f.module_at('acceptance_lab',ROOT/'scripts/apex-lab.py');record=lab.Cache(target['password_file']).read()['stacks'][target['password_record']]
 sql="""set heading off feedback off pages 0
select 'APPS=' || count(*) from apex_applications;
select 'USERS=' || count(*) from dba_users;
select 'WORKSPACE=' || workspace_name || ':' || user_name || ':' || to_char(date_created,'YYYYMMDDHH24MISS') || ':' || to_char(date_last_updated,'YYYYMMDDHH24MISS') || ':' || account_locked
from apex_workspace_apex_users where workspace_name='E1_DEV_C' and user_name='LAB_USER';
"""
 output=existing.run_sql((tools['sqlcl']['path'],f.runtime_env(tools)),target,{'user':'SYS','password':record['passwords']['SYS_PASSWORD']},sql,'E32_PERSISTED_READ',sysdba=True)
 return '\n'.join(x.strip() for x in output.splitlines() if x.strip().startswith(('APPS=','USERS=','WORKSPACE=')))


def main():
 assert sys.platform=='darwin','This selector requires real macOS native execution; no simulation accepted.'
 sources={}
 for key,url,ref in [('e29','https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git','v2.0.0'),('e30','https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay.git','training/e30/standalone-baseline-v5')]:
  path=ROOT/'.local-apex/e32/sources'/key
  if not path.exists():
   path.parent.mkdir(parents=True,exist_ok=True)
   command('clone-'+key,['/opt/homebrew/bin/git','clone','--depth','1','--branch',ref,url,path],env=os.environ.copy())
  sources[key]=path
 # Current native source, actual latest-stable resolution/install, no inherited tool PATH or cwd.
 latest=cli('latest-stable',['setup'],config=LATEST)
 assert latest['ready'] and all(latest['tools'][k]['requested']=='latest-stable' for k in f.FORMULAE)
 retained=[]
 for name,exe in [('bash','bash'),('git','git'),('gh','gh'),('python','python3'),('podman','podman')]:retained+=['--use',name+'='+shutil.which(exe)]
 standard=cli('qualified-setup',['setup','--tools','bash,git,gh,python,podman,java,sqlcl',*retained,'--select','java='+f.JAVA_BUILD,'--select','sqlcl=25.4.1.022.0618'])
 assert standard['ready']
 tools=f.load_config(CFG)['tools'];target={'service':'//127.0.0.1:1521/FREEPDB1','ords':'http://127.0.0.1:8080/ords/','database':'FREE','pdb':'FREEPDB1','password_file':str(Path.home()/'.config/apex-cicd/passwords.json'),'password_record':'apex-cicd/foundation/default','podman_connection':'apex-cicd'}
 f.save_private(TARGET,target)
 before=inventory();data_before=persisted(tools,target);cache_before=Path(target['password_file']).read_bytes()
 (OUT/'before-observations.json').write_text(json.dumps({'containers':before,'application_observations':data_before},indent=2)+'\n')
 base=['check','--lesson','E29','--operation','database','--repo','rstyczynski/APEX_CICD_E.29_Foundation_2x:read','--project',sources['e29'],'--target',TARGET]
 assert cli('git-only-e27',['check','--lesson','E27','--operation','transfer','--repo','rstyczynski/APEX_CICD_E.32:read'])['ready']
 refused=cli('unsupported-e27-database',['check','--lesson','E27','--operation','database'],1);assert not refused['ready']
 valid=cli('valid-e29',base);assert valid['ready']
 assert any(c['stage']=='oracle' and c['status']=='passed' for c in valid['checks'])
 # Compatible learner-supplied executable selections must pass the same native checks.
 uses=[]
 for name,v in tools.items():uses+=['--use',name+'='+v['path']]
 alt=PRIVATE/'learner-tools.json'
 result=cli('compatible-existing',['setup',*uses],config=alt);assert result['ready']
 result=cli('compatible-existing-check',base,config=alt);assert result['ready']
 cfg_before=CFG.read_bytes()
 unavailable=cli('unavailable-version',['setup','--tools','git','--select','git=0.0.1'],1)
 assert not unavailable['ready'] and CFG.read_bytes()==cfg_before
 assert unavailable['tools']['git']['requested']=='0.0.1'
 latest_tools=f.load_config(LATEST)['tools']
 bad=cli('wrong-sqlcl',base+['--use','sqlcl='+latest_tools['sqlcl']['path']],1)
 assert any(c['resource']=='SQLcl release/build' and c['status']=='failed' for c in bad['checks'])
 assert any(c['stage']=='oracle' and c['status']=='blocked' for c in bad['checks'])
 bad=cli('wrong-java',base+['--use','java='+latest_tools['java']['path']],1)
 assert any(c['resource']=='Java lesson handoff' and c['status']=='failed' for c in bad['checks'])
 wrong=PRIVATE/'wrong-database.json';f.save_private(wrong,target|{'database':'WRONG_DATABASE'})
 bad=cli('wrong-database',[*base[:-1],wrong],1)
 assert any(c['stage']=='oracle' and c['status']=='failed' and 'ORA-20440' in c['observed'] for c in bad['checks'])
 wrong_pdb=PRIVATE/'wrong-pdb.json';f.save_private(wrong_pdb,target|{'pdb':'WRONGPDB'})
 bad=cli('wrong-pdb',[*base[:-1],wrong_pdb],1)
 assert any(c['stage']=='podman' and c['status']=='failed' and 'PDB' in c['observed'] for c in bad['checks'])
 wrong_http=PRIVATE/'crossed-ords.json';f.save_private(wrong_http,target|{'ords':'http://127.0.0.1:8082/ords/'})
 bad=cli('crossed-ords',[*base[:-1],wrong_http],1)
 assert any(c['stage']=='podman' and c['status']=='failed' and 'crossed instance' in c['observed'] for c in bad['checks'])
 # Actual API authority can work while the selected Git's HTTPS credentials fail.
 bad_env=ENV|{'GIT_CONFIG_GLOBAL':os.devnull,'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_COUNT':'1','GIT_CONFIG_KEY_0':'credential.helper','GIT_CONFIG_VALUE_0':''}
 read=['check','--lesson','E28','--operation','review','--review-pr','1','--repo','rstyczynski/APEX_CICD_E.32:read']
 result=cli('api-pass-git-refusal',read,1,env=bad_env)
 assert any(c['stage']=='github' and c['status']=='passed' for c in result['checks'])
 assert any(c['stage']=='git' and c['status']=='failed' for c in result['checks'])
 assert cli('readonly-review',read)['ready']
 publish=['check','--lesson','E28','--operation','publish','--repo','rstyczynski/APEX_CICD_E.32:write']
 assert cli('authorized-publication-precheck',publish)['ready']
 # Real low-authority token observation must be from current companion source.
 receipt=ROOT/'progress/E.32/tests/readonly-token-current'
 manifests=list(receipt.rglob('readonly-token.json'))
 assert manifests,'Run the current E.32 hosted contents:read token scenario and download its artifact first.'
 denied=json.loads(manifests[0].read_text());assert permission_refusal(denied,'rstyczynski/APEX_CICD_E.32')
 reviews=list(receipt.rglob('readonly-review.json'));assert reviews,'Same limited-token review snapshot required.'
 limited=json.loads(reviews[0].read_text());assert limited['ready'] and all(c['status']=='passed' for c in limited['checks'])
 assert any(c['stage']=='github' and c.get('permission')=='read' and c.get('granted') is True for c in limited['checks'])
 assert any(c['stage']=='git' and c['status']=='passed' for c in limited['checks'])
 assert len([c for c in limited['checks'] if c['stage']=='review' and c['status']=='passed'])==3
 content_only=list(receipt.rglob('contents-only-review.json'));assert content_only
 content=json.loads(content_only[0].read_text());assert not content['ready'] and any(c['stage']=='review' and c['status']=='failed' for c in content['checks'])
 assert all(any(c['stage']==stage and c['status']=='passed' for c in content['checks']) for stage in ['github','git'])
 assert (receipt/'source-binding.json').exists(),'Hosted current-source binding receipt required.'
 binding=json.loads((receipt/'source-binding.json').read_text())
 assert binding['foundation_sha256']==hashlib.sha256((ROOT/'scripts/foundation.py').read_bytes()).hexdigest()
 # HTML disable and offline regeneration, with no lab mutation.
 result=cli('no-html',read+['--no-html']);assert result['ready'] and not (OUT/'no-html.html').exists()
 command('regenerate',['/bin/bash',ROOT/'scripts/foundation.sh','report','--snapshot',OUT/'no-html.json','--html',OUT/'regenerated.html'])
 assert 'Historical snapshot' in (OUT/'regenerated.html').read_text()
 # Failed exports must not allow the caller to enter a dependent command.
 import shlex
 stale=PRIVATE/'stale.json';stale_data=f.load_config(CFG);stale_data['tools']['git']['path']=str(PRIVATE/'missing-git');f.save_private(stale,stale_data)
 for label,provider in [('stale-selection',["/bin/bash",str(ROOT/'scripts/foundation.sh'),'env','--config',str(stale)]),('missing-checkout',["/bin/bash",str(PRIVATE/'missing-checkout/scripts/foundation.sh'),'env'])]:
  body='FOUNDATION_ENV=$('+shlex.join(provider)+') && eval "$FOUNDATION_ENV" && printf NEXT_STEP_ENTERED'
  refused=command('handoff-refusal-'+label,['/bin/bash','--noprofile','--norc','-c',body],127 if label=='missing-checkout' else 2)
  assert 'NEXT_STEP_ENTERED' not in refused.stdout
 # Actual next existing lesson check must reject the wrong Java too.
 import shlex
 bad_body='FOUNDATION_ENV=$('+shlex.join(['/bin/bash',str(ROOT/'scripts/foundation.sh'),'env','--config',str(CFG),'--use','java='+latest_tools['java']['path']])+') && eval "$FOUNDATION_ENV" && '+shlex.join(['/bin/bash',str(ROOT/'sprint-work/E.29/check-tools.sh')])
 result=command('existing-next-check-wrong-java',['/bin/bash','--noprofile','--norc','-c',bad_body],1,env=ENV|{'E29_DB_CONNECT':target['service'],'E29_ORDS_URL':target['ords']})
 assert 'Java 21.0.12.1+1' in result.stdout and 'WRONG BUILD' in result.stdout
 # Apply the exact selected environment in fresh Bash and execute the real next tool checks.
 for lesson,source in [('e29',ROOT),('e30',sources['e30'])]:
  cfg=CFG
  if lesson=='e30':
   cfg=PRIVATE/'e30.json';f.save_private(cfg,f.load_config(CFG))
   assert cli('qualified-e30-setup',['setup','--tools','sqlcl','--select','sqlcl=25.4.2.37.1654'],config=cfg)['ready']
   result=cli('valid-e30',['check','--lesson','E30','--operation','database','--repo','rstyczynski/APEX_CICD_E.30_Name_Limit_Replay:read','--project',sources['e30'],'--target',TARGET],config=cfg)
   assert result['ready']
  import shlex
  body='FOUNDATION_ENV=$('+shlex.join(['/bin/bash',str(ROOT/'scripts/foundation.sh'),'env','--config',str(cfg)])+') && eval "$FOUNDATION_ENV" && '+shlex.join(['/bin/bash',str(source/'sprint-work/E.29/check-tools.sh')])
  command('fresh-bash-next-check-'+lesson,['/bin/bash','--noprofile','--norc','-c',body],env=ENV|{'E29_DB_CONNECT':target['service'],'E29_ORDS_URL':target['ords']})
  exports=command('selected-environment-'+lesson,['/bin/bash',ROOT/'scripts/foundation.sh','env','--config',cfg]).stdout
  resolved=command('resolved-environment-'+lesson,['/bin/bash','--noprofile','--norc','-c',exports+'\n'+'for executable in bash git gh python3 java sql podman; do command -v "$executable"; done']).stdout.splitlines()
  selected=f.load_config(cfg)['tools']
  for name,path in zip(['bash','git','gh','python','java','sqlcl','podman'],resolved):assert os.path.samefile(path,selected[name]['path']),(name,path,selected[name]['path'])
 after=inventory();data_after=persisted(tools,target)
 assert before==after,'A native workload identity/state changed during readiness qualification.'
 assert data_before==data_after,'Native app/user/workspace observations changed.'
 assert cache_before==Path(target['password_file']).read_bytes(),'Private password record changed.'
 (OUT/'after-observations.json').write_text(json.dumps({'containers':after,'application_observations':data_after,'private_password_file_unchanged':True},indent=2)+'\n')
 receipt={'source_sha256':hashlib.sha256((ROOT/'scripts/foundation.py').read_bytes()).hexdigest(),'timestamp':STAMP,'native':True,'result':'passed','evidence':str(OUT.relative_to(ROOT)), 'limits':'Prepared macOS host/fresh minimal-PATH shells, existing selected local stack. Crossed-port native refusal plus two-record unit contract; no two-stack native replay. Inventory and listed Oracle observations are narrower than every database row. Browser/print/VS Code visual interaction is a separate required check.'}
 (OUT/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');(ROOT/'progress/E.32/tests/native-latest.json').write_text(json.dumps(receipt,indent=2)+'\n')
 print('NATIVE_FOUNDATION_ACCEPTANCE_PASS: real tools, source builds, GitHub/Git, Oracle/APEX/ORDS, refusals, handoff and preserved observations. Visual acceptance separate.',flush=True)

if __name__=='__main__':main()
