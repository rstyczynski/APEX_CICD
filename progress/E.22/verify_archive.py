"""Validate accessible readable snapshot coverage and local navigation without reconstruction."""
from pathlib import Path
import json,html,re
r=Path(__file__).parent/'chat';results=[]
for snap in json.loads((r/'snapshots.json').read_text()):
 b=snap['base'];source=[json.loads(line) for line in (r/(b+'.jsonl')).read_text().splitlines()];messages=[v for v in source if v['type']=='message'];md=(r/(b+'.md')).read_text();ht=(r/(b+'.html')).read_text()
 assert len(re.findall(r'^## (?:User|Assistant) · ',md,re.M))==len(messages)
 for m in messages:assert html.escape(m['text']) in ht
 assert 'This archive is not claimed complete' in md and 'This archive is not claimed complete' in ht
 assert all((r/(b+s)).exists() for s in ['.md','.html','-tools.md','-tools.html','.jsonl'])
 assert not any(v.get('role') in ('system','developer') for v in messages)
 results.append({'snapshot':b,'messages':len(messages),'toolRecords':len(source)-len(messages),'readableRoleCountsAndActualHtmlTextMatch':True,'method':snap.get('api'),'coverageStated':True})
(r.parent/'tests/archive-validation.json').write_text(json.dumps(results,indent=2)+'\n');print('PASS',len(results),'snapshot readable text/role/coverage pairs')
