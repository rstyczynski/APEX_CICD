"""Read GitHub PR/ref/check receipts without changing hosted state."""
from pathlib import Path
import subprocess,json,datetime
root=Path(__file__).parent

def api(path):return json.loads(subprocess.check_output(['gh','api',path]))
out={'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'repositories':{}}
for name in ['APEX_CICD_E.30','APEX_CICD_E.30_Foundation_2x']:
 base='repos/rstyczynski/'+name;data={'branches':{},'tags':{},'pull_requests':[]}
 for b in api(base+'/branches?per_page=100'):data['branches'][b['name']]=b['commit']['sha']
 for b in api(base+'/tags?per_page=100'):data['tags'][b['name']]=b['commit']['sha']
 for p in api(base+'/pulls?state=all&per_page=100'):
  v={k:p[k] for k in ['number','title','html_url','state','merged_at','merge_commit_sha','body']}
  v['base']={'ref':p['base']['ref'],'sha':p['base']['sha']};v['head']={'ref':p['head']['ref'],'sha':p['head']['sha']}
  v['commits']=[{'sha':c['sha'],'message':c['commit']['message'],'parents':[x['sha'] for x in c['parents']]} for c in api(base+f'/pulls/{p["number"]}/commits?per_page=100')]
  v['checks']=[{k:c[k] for k in ['name','status','conclusion','html_url','head_sha']} for c in api(base+'/commits/'+p['head']['sha']+'/check-runs?per_page=100')['check_runs']]
  data['pull_requests'].append(v)
 out['repositories'][name]=data
(root/'tests/hosted-evidence.json').write_text(json.dumps(out,indent=2)+'\n')
print('Captured ref/PR/ordered-commit/check receipts for',len(out['repositories']),'sprint repositories')
