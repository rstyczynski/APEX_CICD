"""Read the live static resources and compare their exact bytes with the reviewed Pages tree."""
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import hashlib,json,subprocess,datetime,re
r=Path(__file__).resolve().parent;pages=r.parents[1]/'.local-apex/e30/pages-final';base='https://rstyczynski.github.io/APEX_CICD/'
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='a' and a.get('href'):self.links.append(a['href'])
paths=['training/foundation/index.html','training/index.html']
for slug in ['selective-sql-transfers','receiving-pull-requests','apex-page-transfer-and-migration','branch-and-release-workflow']:
 for mode in ['cli','vscode']:paths.append('training/foundation/'+slug+'/?mode='+mode)
for folder in ['training/e30/','training/foundation/branch-and-release-workflow/']:
 paths.extend(folder+x for x in ['index.html','sprint_E.30_user_manual.css','screenshots/index.html','sprint_E.30_increment_demo.pptx','sprint_E.30_requirements_evidence.md','sprint_E.30_closure.md','sprint_E.30_completion_report.md','sprint_E.30_documentation_audit.md'])
 for x in json.loads((r/'screenshots/captures.json').read_text()):paths.append(folder+'screenshots/'+x['file'])
 for x in json.loads((r/'screenshots/captures.json').read_text()):
  for raw in re.findall(r'raw/[\w.\-]+?\.(?:png|jpg|jpeg)',x.get('framing','')):paths.append(folder+'screenshots/'+raw)
def check(p):
 u=base+p;data=urlopen(Request(u,headers={'Cache-Control':'no-cache'}),timeout=30).read();clean=p.split('?')[0];local=pages/clean
 if clean.endswith('/'):local=local/'index.html'
 expected=local.read_bytes();assert data==expected,'Published bytes differ: '+p
 result={'path':p,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'match':True}
 if p.endswith('/?mode=cli') or p.endswith('/?mode=vscode'):
  d=Links();d.feed(data.decode());assert any(urljoin(u,x).rstrip('/')==base+'training/foundation' for x in d.links),'Missing series backlink '+p
 return result
with ThreadPoolExecutor(max_workers=6) as pool:out=list(pool.map(check,dict.fromkeys(paths)))
receipt={'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pages_revision':subprocess.check_output(['git','-C',str(pages),'rev-parse','HEAD'],text=True).strip(),'method':'HTTP200 and exact reviewed-tree resource byte comparison; native Chrome mode/navigation inspection is separate','resources':out,'pass':True}
(r/'tests/publication-resources.json').write_text(json.dumps(receipt,indent=2)+'\n');print('PASS: live byte identity and master backlinks for',len(out),'resources')
