"""Check local evidence links and HTML anchors without executing recorded content."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,re
root=Path(__file__).parent
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  for k in ['href','src']:
   if k in a:self.links.append(a[k])
checked=0;bad=[]
for p in root.rglob('*'):
 if p.suffix not in ['.html','.md']:continue
 if p.suffix=='.html':
  parser=Links();parser.feed(p.read_text());links=parser.links
 else:
  # Code blocks and recorded transcript commands are content, not navigation.
  lines=[];fence=0
  for line in p.read_text().splitlines():
   match=re.match(r'^(`{3,})',line)
   if match:
    if not fence:fence=len(match[1])
    elif len(match[1])>=fence:fence=0
    continue
   if not fence:lines.append(line)
  content='\n'.join(lines)
  links=re.findall(r'(?<!!)\[[^\]]+\]\(([^\s)]+)\)',content)
 for link in links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  q=p.parent/unquote(u.path) if u.path else p
  if not q.exists():bad.append([str(p),link,'missing target']);continue
  if u.fragment and q.suffix=='.html':
   t=Links();t.feed(q.read_text())
   if unquote(u.fragment) not in t.ids:bad.append([str(p),link,'missing HTML anchor'])
  checked+=1
report={'checked':checked,'failures':bad};(root/'tests/local-links.json').write_text(json.dumps(report,indent=2)+'\n')
print('Checked',checked,'local links; failures',len(bad))
for row in bad[:15]:print(*row)
raise SystemExit(bool(bad))
