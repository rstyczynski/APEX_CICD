"""Read-only final delivery checks; native/UI behavior has separate evidence."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import base64,datetime,hashlib,html,json,re,subprocess,zipfile
R=Path(__file__).resolve().parent
ROOT=R.parents[1]
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
class SafeHTML(HTMLParser):
 def handle_starttag(self,tag,attrs):
  assert tag not in ('script','iframe','object','embed'),f'Active HTML tag: {tag}'
  for k,v in attrs:
   assert not k.lower().startswith('on'),'Event handler'
   if k=='src':assert not urlsplit(v).scheme,'External asset'
pages=list((R/'chat').glob('*.html'))+[R/'screenshots/index.html',R/'tests/browser-interactions.html']
for p in pages:SafeHTML().feed(p.read_text())
(R/'tests/html-safety-check.json').write_text(json.dumps(dict(time=now(),pages=len(pages),result='pass',checks='No active script/embed/iframe/object/event handlers or external src assets in readable archive/gallery/browser record'),indent=2)+'\n')
files=[R/f'sprint_E.31_{x}.md' for x in ('implementation','tests','user_manual','increment_demo','handover','documentation','closure','wrapup','requirements_evidence')]
blocks=0;links=0
for p in files:
 s=p.read_text()
 for b in re.findall(r'```(?:bash|sh)\n(.*?)```',s,re.S):
  assert not re.search(r'(?m)^\s*exit(?:\s|$)',b)
  subprocess.run(['bash','-n'],input=b,text=True,check=True);blocks+=1
 for raw in re.findall(r'\[[^\]]+\]\(([^)]+)\)',s):
  u=urlsplit(raw)
  if u.scheme or u.netloc:continue
  q=p.parent/unquote(u.path) if u.path else p
  assert q.exists(),str(p)+': '+raw
  links+=1
sql=re.findall(r'```sql\n(.*?)```',(R/'sprint_E.31_user_manual.md').read_text(),re.S)
for b,f in zip(sql,['scripts/apex-db-install.sql','scripts/apex-db-verify.sql','docs/training/scripts/provision-apex-workspace.sql']):assert b.strip()==(ROOT/f).read_text().strip(),f
trace=list((ROOT/'progress/backlog/PBI-136').iterdir());assert len(trace)==5 and all(x.is_symlink() and x.exists() for x in trace)
(R/'tests/document-static-check.json').write_text(json.dumps(dict(time=now(),markdown_files=len(files),local_file_links_resolved=links,bash_blocks_syntax_checked=blocks,complete_sql_blocks_compared=3,traceability_links=5,result='pass',limits='Syntax/source/link checks, not clipboard execution or fresh desktop.'),indent=2)+'\n')
cache=json.loads((Path.home()/'.config/apex-cicd-e31/passwords.json').read_text());vals={v for x in cache['stacks'].values() for v in x['passwords'].values()};needles={n for v in vals for n in (v,html.escape(v),json.dumps(v)[1:-1],base64.b64encode(v.encode()).decode())};bad=[];n=0
for p in R.rglob('*'):
 if not p.is_file():continue
 sources=[]
 if p.suffix=='.zip':
  with zipfile.ZipFile(p) as z:sources=[(str(p)+':'+x,z.read(x).decode('utf8','ignore')) for x in z.namelist() if x.endswith(('.md','.html'))]
 elif p.suffix in ('.md','.html','.json','.jsonl','.log','.py','.mjs'):sources=[(str(p),p.read_text(errors='replace'))]
 for name,s in sources:
  n+=1
  if any(v and v in s for v in needles) or re.search(r'Aa1_[a-fA-F0-9]{24,64}',s) or re.search(r'QWExX[A-Za-z0-9+/]{32,}={0,2}',s):bad.append(name)
assert not bad,'Private credential match files: '+str(bad)
(R/'tests/privacy-audit.json').write_text(json.dumps(dict(time=now(),text_sources_scanned=n,current_cache_values_checked=len(vals),representations=['raw','HTML escaped','JSON escaped','Base64'],generated_secret_patterns_checked=True,result='pass',limits='Known current values and generated patterns only; no universal unknown-secret claim. Only inspected media enters archive.'),indent=2)+'\n')
print(f'PASS: {len(pages)} safe offline HTML pages, {links} document links, {blocks} Bash blocks, 3 exact SQL sources, 5 symlinks, {n} private-data scans.')
