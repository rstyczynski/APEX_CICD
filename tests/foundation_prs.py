"""Receiving PR provenance and Oracle qualification; native tools own delivery."""
import copy,json,subprocess,sys,tempfile
from pathlib import Path
from foundation_partners import git
ROOT=Path(__file__).resolve().parents[1]
ORIGINALS={'forward':['1c12d620f2263e3962493669cd31bd6c1ff5e966'],'reverse':['fee54cf54c91240186d4ca5923de02922ad5246c','83c6bfbaa1bebf6943be953df62397d5910aa17c','a2df0c83fd6cee92fa245895c0a7aedb0d9175f6']}

def validate_selection(direction,originals):
 assert originals==ORIGINALS[direction], 'wrong original selection/order'

def validate(rec,pr,commits,checks,log):
 assert 'TESTED_CANDIDATE='+rec['candidate'] in log
 assert pr['merged'] and pr['base']['ref']=='main'
 assert pr['base']['sha']==rec['base'] and pr['head']['sha']==rec['head'] and pr['merge_commit_sha']==rec['merge']
 assert [c['sha'] for c in commits]==rec['receiving']
 assert len(rec['receiving'])==len(rec['sources'])==len(rec['originals'])
 for c,source in zip(commits,rec['sources']):assert '(cherry picked from commit '+source+')' in c['commit']['message']
 assert any(c['name']=='receiving-fixture' and c['conclusion']=='success' and c['head_sha']==rec['head'] for c in checks['check_runs'])

def unit():
 with tempfile.TemporaryDirectory(prefix='e28-pr-') as d:
  a=Path(d)/'one';b=Path(d)/'two'
  for p,line,base in [(a,'1x',ORIGINALS['forward'][0]),(b,'2x','c590048')]:
   git(ROOT,'clone','--quiet',str(ROOT/('progress/E.27/tests/foundation-'+line+'.bundle')),str(p))
   git(p,'config','user.email','fixture@example.invalid');git(p,'config','user.name','Receiving fixture');git(p,'checkout','-B','main',base)
  base=git(b,'rev-parse','main').stdout.strip()
  git(b,'remote','add','partner',str(a));git(b,'fetch','partner','main');git(b,'switch','-c','receive/trim-name');git(b,'cherry-pick','-x',*ORIGINALS['forward'])
  assert git(b,'rev-list','--count',base+'..HEAD').stdout.strip()=='1'
  assert git(b,'rev-parse','main').stdout.strip()==base
  assert git(b,'diff','--name-only',base,'HEAD').stdout.split()==['sql/format_message.sql']
  assert ORIGINALS['forward'][0] in git(b,'log','-1','--format=%B').stdout
  # Bundle contains immutable original reverse history. Fetch it without replacing the receiving main.
  git(a,'fetch',str(ROOT/'progress/E.27/tests/foundation-2x.bundle'),'refs/heads/main:refs/remotes/partner/main')
  reverse_base=git(a,'rev-parse','main').stdout.strip();git(a,'switch','-c','receive/name-limit');git(a,'cherry-pick','-x',*ORIGINALS['reverse'])
  commits=git(a,'rev-list','--reverse',reverse_base+'..HEAD').stdout.split();assert len(commits)==3
  for commit,source in zip(commits,ORIGINALS['reverse']):assert source in git(a,'show','-s','--format=%B',commit).stdout
  assert git(a,'rev-parse','main').stdout.strip()==reverse_base
  assert not (a/'sql/diagnostics.sql').exists()
  assert (a/'sql/install.sql').read_text().index('@@greeting_limit.sql')<(a/'sql/install.sql').read_text().index('@@format_message.sql')
  for bad in [list(reversed(ORIGINALS['reverse'])),ORIGINALS['reverse']+['874ab1719dfc288a5440eedb8edf1b6d6786f972']]:
   try:validate_selection('reverse',bad)
   except AssertionError:pass
   else:raise AssertionError('invalid original selection accepted')
 r={'base':'b','head':'h','merge':'m','candidate':'c','receiving':['h'],'sources':['s'],'originals':['s']}
 pr={'merged':True,'base':{'ref':'main','sha':'b'},'head':{'sha':'h'},'merge_commit_sha':'m'}
 cs=[{'sha':'h','commit':{'message':'fix\n(cherry picked from commit s)'}}];checks={'check_runs':[{'name':'receiving-fixture','conclusion':'success','head_sha':'h'}]}
 validate(r,pr,cs,checks,'TESTED_CANDIDATE=c')
 for field in ['base','head','merge','candidate']:
  bad=copy.deepcopy(r);bad[field]='wrong'
  try:validate(bad,pr,cs,checks,'TESTED_CANDIDATE=c')
  except AssertionError:pass
  else:raise AssertionError('wrong '+field+' accepted')
 print('PASS UT-131 actual pinned Foundation selections, source order, main preservation, diagnostics exclusion and candidate/check identity refusal')

def api(path):return json.loads(subprocess.check_output(['gh','api',path],text=True))

def integration():
 records=json.loads((ROOT/'progress/E.28/tests/transfers.json').read_text())
 assert len(records)==2
 assert {r['direction'] for r in records}==set(ORIGINALS)
 for r in records:
  validate_selection(r['direction'],r['originals'])
  stem='repos/'+r['repo'];pr=api(stem+'/pulls/'+str(r['pr']));commits=api(stem+'/pulls/'+str(r['pr'])+'/commits');checks=api(stem+'/commits/'+r['head']+'/check-runs')
  log=subprocess.check_output(['gh','run','view',str(r['run']),'--repo',r['repo'],'--log'],text=True)
  validate(r,pr,commits,checks,log)
  protection=api(stem+'/branches/main/protection')
  assert protection['required_status_checks']['strict'] and 'receiving-fixture' in protection['required_status_checks']['contexts']
  assert protection['enforce_admins']['enabled']
  with tempfile.TemporaryDirectory(prefix='e28-qualified-') as d:
   p=Path(d)/'source';subprocess.run(['git','clone','--quiet','https://github.com/'+r['repo']+'.git',str(p)],check=True)
   git(p,'fetch','https://github.com/'+r['source_repo']+'.git','main')
   bundle='foundation-1x.bundle' if r['direction']=='forward' else 'foundation-2x.bundle'
   git(p,'fetch',str(ROOT/'progress/E.27/tests'/bundle),'refs/heads/main')
   candidate=api(stem+'/git/commits/'+r['candidate'])
   merged=api(stem+'/git/commits/'+r['merge'])
   assert candidate['tree']['sha']==merged['tree']['sha']
   git(p,'checkout','--detach',r['merge']);git(p,'merge-base','--is-ancestor',r['base'],r['head'])
   assert git(p,'rev-list','--reverse',r['base']+'..'+r['head']).stdout.split()==r['receiving']
   assert 'diagnostic' not in git(p,'diff','--name-only',r['base'],r['head']).stdout
   assert set(git(p,'diff','--name-only',r['base'],r['head']).stdout.split())==set(r['paths'])
   for source,received in zip(r['sources'],r['receiving']):
    def patch(sha):
     raw=git(p,'show','--format=',sha).stdout
     return subprocess.run(['git','patch-id','--stable'],input=raw,text=True,capture_output=True,check=True).stdout.split()[0]
    assert patch(source)==patch(received)
   for original,source in zip(r['originals'],r['sources']):assert patch(original)==patch(source)
   subprocess.run([sys.executable,str(ROOT/'sprint-work/E.28/verify_fixture.py'),str(p),r['direction']+'-merged'],cwd=ROOT,check=True)
 print('PASS IT-131 current native GitHub PR/check provenance, exact selection, merge identity and independent Oracle contracts')
if __name__=='__main__':globals()[sys.argv[1]]()
