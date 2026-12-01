"""Local evidence/HTML/Markdown links and disclosure checks; actual UI review is separate."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,re
R=Path(__file__).resolve().parents[2];S=Path(__file__).parent
class Links(HTMLParser):
 def __init__(self):super().__init__();self.urls=[];self.ids=set();self.scripts=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  if tag in ('a','img'):
   u=a.get('href' if tag=='a' else 'src')
   if u:self.urls.append(u)
  if tag=='script':self.scripts+=1
cache={}
def links(p):
 if p not in cache:
  x=Links();x.feed(p.read_text());cache[p]=x
 return cache[p]
def anchor(p,fragment):
 if p.suffix=='.html':return fragment in links(p).ids
 if p.suffix=='.md':
  headings=re.findall(r'^#{1,6}\s+(.+)$',p.read_text(),re.M)
  # GitHub heading slug for the ASCII heading names referenced here.
  slugs=[re.sub(r'[^\w\- ]','',x.lower()).replace(' ','-') for x in headings]
  return fragment in slugs
 return True
def check(owner,url):
 u=urlsplit(url)
 if u.scheme or u.netloc:return
 p=(owner.parent/unquote(u.path)).resolve() if u.path else owner.resolve()
 if not p.exists():raise RuntimeError('missing link '+str(owner.relative_to(R))+': '+url)
 if u.fragment and not anchor(p,u.fragment):raise RuntimeError('missing anchor '+str(owner.relative_to(R))+': '+url)
def outside_code(value):
 out=[];mark=None;size=0
 for line in value.splitlines():
  m=re.match(r'^\s*(`{3,}|~{3,})',line)
  if m:
   token=m.group(1)
   if mark is None:mark=token[0];size=len(token)
   elif token[0]==mark and len(token)>=size:mark=None;size=0
   continue
  if mark is None:out.append(line)
 return '\n'.join(out)
count=0
for p in [*S.glob('*.md'),S/'screenshots/evidence-index.md',*list((S/'chat').glob('*.md'))]:
 t=outside_code(p.read_text())
 for url in re.findall(r'\[[^\]]*\]\(([^)]+)\)',t):check(p,url);count+=1
for p in [S/'screenshots/index.html',*sorted((S/'chat').glob('*.html'))]:
 parsed=links(p)
 if parsed.scripts:raise RuntimeError('executable transcript/gallery script '+str(p))
 for url in parsed.urls:check(p,url);count+=1
walk=(S/'sprint_E.20_increment_demo.md').read_text()
for p in [R/'sprint-work/E.19/application.sql',*[(R/'sprint-work/E.20')/f for f in ['baseline.sql','feature-page.sql','feature-a.sql','feature-b.sql','feature-c.sql','retained-data.sql','assert-selected.sql','observe.sql']]]:
 if p.read_text().rstrip() not in walk:raise RuntimeError('incomplete SQL disclosure '+str(p))
idx=(S/'screenshots/evidence-index.md').read_text()
for p in (S/'screenshots').glob('*.png'):
 if p.name not in idx:raise RuntimeError('unindexed screenshot '+p.name)
for p in (S/'chat').glob('*-tools.html'):
 t=p.read_text()
 if '<script' in t.lower():raise RuntimeError('unescaped tool script '+p.name)
print(f'PASS {count} local Markdown/HTML/image/tool links and anchors; complete SQL disclosures; captures indexed; transcript HTML escaped and script-free. Actual display/navigation/slide review is recorded separately.')
