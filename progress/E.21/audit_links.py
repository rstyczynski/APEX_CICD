"""Validate authored delivery links; quoted conversation/tool content remains an immutable record."""
import html,json,re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
R=Path(__file__).resolve().parents[2];D=Path(__file__).parent
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id'in a:self.ids.add(a['id'])
  for k in ['href','src']:
   if k in a:self.links.append(a[k])
def anchors(p):
 if p.suffix=='.html':
  a=Links();a.feed(p.read_text());return a.ids
 text=p.read_text();seen={};ids=set(re.findall(r'<a[^>]*id=[\'"]([^\'"]+)',text))
 for heading in re.findall(r'^#{1,6}\s+(.+)$',text,re.M):
  slug=re.sub(r'[^\w\- ]','',heading.lower()).replace(' ','-');n=seen.get(slug,0);seen[slug]=n+1;ids.add(slug+(f'-{n}' if n else ''))
 return ids
files=list(D.glob('*.md'))+[D/'screenshots/index.html',D/'screenshots/evidence-index.md',D/'chat/index.md',D/'chat/index.html',R/'README.md']
files=list(dict.fromkeys(files+list((D/'chat').glob('*.html'))))
issues=[];count=0
for p in files:
 s=p.read_text()
 if p.suffix=='.html':a=Links();a.feed(s);links=a.links
 else:
  s=re.sub(r'```.*?```','',s,flags=re.S);links=re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',s)+re.findall(r'!\[[^\]]*\]\(([^)]+)\)',s)
 for link in links:
  link=html.unescape(link).strip('<>');u=urlsplit(link)
  if u.scheme or u.netloc:continue
  q=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve();count+=1
  if not q.exists():issues.append({'file':str(p.relative_to(R)),'link':link,'problem':'missing path'});continue
  if u.fragment and q.is_file() and q.suffix in ['.md','.html'] and unquote(u.fragment)not in anchors(q):issues.append({'file':str(p.relative_to(R)),'link':link,'problem':'missing anchor'})
for p in (R/'progress/backlog/PBI-089').glob('*'):
 if p.is_symlink() and not p.exists():issues.append({'file':str(p.relative_to(R)),'problem':'broken traceability symlink'})
receipt={'checked':count,'authoredFiles':len(files),'issues':issues,'scope':'Authored E.21 narrative, gallery, chat indexes, README and PBI089 links. Immutable quoted transcript content is not rewritten.'}
(D/'tests/link-audit.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2));raise SystemExit(bool(issues))
