"""Check local evidence/image/navigation links and source consistency without driving a browser."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import re,json,subprocess,hashlib
r=Path(__file__).resolve().parent;project=r.parents[1]
class Doc(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set();self.images=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'):self.ids.add(a['id'])
  for key in ['href','src']:
   if a.get(key):self.links.append(a[key])
  if tag=='img':self.images.append(a.get('src'))
cache={}
def anchors(p):
 if p not in cache:
  if p.suffix=='.html':d=Doc();d.feed(p.read_text());cache[p]=d.ids
  elif p.suffix=='.md':
   text=p.read_text();ids=set(re.findall(r'id=[\"\']([^\"\']+)',text))
   ids.update(re.findall(r'^#{1,6}\s+.*?\{#([^\s}]+)[^}]*\}\s*$',text,re.M))
   for h in re.findall(r'^#{1,6}\s+(.+)$',text,re.M):ids.add(re.sub(r'[^\w\- ]','',h.lower()).strip().replace(' ','-'))
   cache[p]=ids
  else:cache[p]=set()
 return cache[p]
fail=[];checked=0;files=list(r.glob('*.html'))+list((r/'chat').glob('*.html'))+[r/'screenshots/index.html',project/'docs/training/index.html']
for p in files:
 d=Doc();d.feed(p.read_text())
 for link in d.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  q=(p.parent/unquote(u.path)).resolve() if u.path else p
  if q.is_dir():q=q/'index.html'
  checked+=1
  if not q.exists():fail.append({'source':str(p.relative_to(project)),'link':link,'reason':'missing file'})
  elif u.fragment and q.suffix in ['.md','.html'] and unquote(u.fragment) not in anchors(q):fail.append({'source':str(p.relative_to(project)),'link':link,'reason':'missing anchor'})
# Markdown navigation is checked separately from fenced execution source.
for p in r.glob('*.md'):
 text=re.sub(r'```.*?```','',p.read_text(),flags=re.S)
 for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',text):
  u=urlsplit(link.strip('<>'))
  if u.scheme or u.netloc:continue
  q=(p.parent/unquote(u.path)).resolve() if u.path else p
  if q.is_dir():q=q/'index.html'
  checked+=1
  if not q.exists():fail.append({'source':str(p.relative_to(project)),'link':link,'reason':'missing Markdown target'})
  elif u.fragment and q.suffix in ['.md','.html'] and unquote(u.fragment) not in anchors(q):fail.append({'source':str(p.relative_to(project)),'link':link,'reason':'missing Markdown anchor'})

# The displayed SQL must match the exact file run in the release chapter.
manual=(r/'sprint_E.30_user_manual.md').read_text()
check=project/'sprint-work/E.30/name-limit/check-release.sql'
verification = manual.split('### Verify the boundary and the configurable limit', 1)[-1].split('## 5.', 1)[0]
sql_sources = re.findall(r"<<'SQL'\n(.*?)\nSQL\n", verification, re.S)
script = check.read_text().rstrip()
if sql_sources != [script]:
 fail.append({'source':str(check.relative_to(project)),'reason':'displayed verification SQL is missing or differs'})
worksheet = '\n'.join(
 line for line in script.splitlines()
 if not line.startswith('whenever ') and line != 'exit success'
)
worksheet_sources = re.findall(r'```\{\.sql \.editor-input\}\n(.*?)\n```', verification, re.S)
if worksheet_sources != [worksheet]:
 fail.append({'source':str(check.relative_to(project)),'reason':'worksheet verification SQL is missing or differs'})
ledger=json.loads((r/'screenshots/captures.json').read_text())
for x in ledger:
 if not (r/'screenshots'/x['file']).exists():fail.append({'source':'capture ledger','reason':'missing image','link':x['file']})
# Provenance frames named in captions must also survive the clean checkout.
for x in ledger:
 for raw in re.findall(r'raw/[\w.\-]+?\.(?:png|jpg|jpeg)',x.get('framing','')):
  if not (r/'screenshots'/raw).exists():fail.append({'source':'capture framing provenance','reason':'missing raw frame','link':raw})
result={'scope':'E.30 local HTML, full readable chat archive, screenshot gallery, local series index and synchronized complete SQL','html_files':len(files),'local_links_checked':checked,'displayed_SQL_sources':len(sql_sources)+len(worksheet_sources),'gallery_captures':len(ledger),'failures':fail,'pass':not fail}
(r/'tests/document-static-check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2)[:7000]);raise SystemExit(bool(fail))
