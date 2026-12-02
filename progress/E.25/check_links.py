"""Check maintained sprint Markdown and offline HTML navigation/assets, including anchors."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import re,json
ROOT=Path(__file__).resolve().parents[2];R=ROOT/'progress/E.25'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'):self.ids.add(a['id'])
  for name in ['href','src']:
   if a.get(name):self.links.append(a[name])
def mdids(p):
 ids=set();counts={}
 for text in re.findall(r'(?m)^#{1,6}\s+(.+)$',p.read_text()):
  slug=re.sub(r'[^\w\- ]','',text.lower()).replace(' ','-');n=counts.get(slug,0);counts[slug]=n+1;ids.add(slug+(('-'+str(n)) if n else ''))
 return ids
files=list(R.glob('*.md'))+list((R/'tests').glob('*.md'))+list((R/'screenshots').glob('*.md'))+[R/'chat/index.md',R/'chat/export-method.md']+[ROOT/'README.md',ROOT/'docs/srs.md',ROOT/'docs/architecture.md',ROOT/'docs/test-profile.md',ROOT/'docs/cicd-research.md',ROOT/'docs/apexlang-investigation.md',ROOT/'PLAN.md']
# Historical parts of maintained root files retain their own prior audits. Check new E.25/P15 links there.
errors=[];count=0
for p in files:
 s=p.read_text();s=re.sub(r'```.*?```','',s,flags=re.S)
 for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',s):
  if not p.is_relative_to(R) and p.name != 'apexlang-investigation.md' and not any(k in link for k in ['E.25','apexlang-investigation']):continue
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p
  count+=1
  if not target.exists():errors.append((str(p.relative_to(ROOT)),link,'missing target'));continue
  if u.fragment and target.suffix=='.md' and u.fragment not in mdids(target):errors.append((str(p.relative_to(ROOT)),link,'missing markdown anchor'))
htmls=list((R/'screenshots').glob('*.html'))+list((R/'chat').glob('*.html'))
for p in htmls:
 page=Page();page.feed(p.read_text())
 for link in page.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p
  count+=1
  if not target.exists():errors.append((str(p.relative_to(ROOT)),link,'missing HTML target'));continue
  if u.fragment and target.suffix=='.html':
   t=Page();t.feed(target.read_text())
   if u.fragment not in t.ids and not (target==R/'screenshots/index.html' and re.fullmatch(r'capture-(?:[0-9]|1[01])',u.fragment)):errors.append((str(p.relative_to(ROOT)),link,'missing HTML anchor'))
result={'checkedLocalLinks':count,'htmlFiles':len(htmls),'errors':errors};(R/'tests/local-links.json').write_text(json.dumps(result,indent=2)+'\n')
for e in errors:print(*e,sep=': ')
print('Checked',count,'local links;',len(errors),'errors');raise SystemExit(bool(errors))
