"""Check documentation artifacts, not product tests or Oracle qualification."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import hashlib,html,json,re,zipfile

ROOT=Path(__file__).resolve().parents[2]
R=Path(__file__).parent
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set();self.tags=[];self.attrs=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);self.tags.append(tag);self.attrs.extend(attrs)
  if a.get('id'):self.ids.add(a['id'])
  self.links.extend(a[k] for k in ('href','src') if a.get(k))
def mdids(p):
 ids=set();counts={}
 for text in re.findall(r'(?m)^#{1,6}\s+(.+)$',p.read_text()):
  slug=re.sub(r'[^\w\- ]','',text.lower()).replace(' ','-');n=counts.get(slug,0);counts[slug]=n+1;ids.add(slug+(('-'+str(n)) if n else ''))
 return ids
errors=[];count=0
def check(p,link,anchors=True):
 global count
 u=urlsplit(link)
 if u.scheme or u.netloc:return
 target=(p.parent/unquote(u.path)).resolve() if u.path else p
 count+=1
 if not target.exists():errors.append((str(p.relative_to(ROOT)),link,'missing target'));return
 if not u.fragment or not anchors:return
 if target.suffix=='.md' and u.fragment not in mdids(target):errors.append((str(p.relative_to(ROOT)),link,'missing Markdown anchor'))
 if target.suffix=='.html':
  v=Page();v.feed(target.read_text())
  if u.fragment not in v.ids:errors.append((str(p.relative_to(ROOT)),link,'missing HTML anchor'))

for p in R.rglob('*.md'):
 if p.name.endswith('-tools.md') or p.name.endswith('-api-tools.md'):continue
 # Actual historical messages retain their wording and historical links.
 transcript=bool(re.match(r'\d{8}T.*_.*\.md$',p.name))
 if transcript:
  for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text().split('## User',1)[0]):check(p,link)
 else:
  text=re.sub(r'```.*?```','',p.read_text(),flags=re.S)
  for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',text):check(p,link)
for p in R.rglob('*.html'):
 v=Page();v.feed(p.read_text())
 for link in v.links:check(p,link)
 if p.parent.name=='chat':
  assert not set(v.tags)&{'script','iframe','object','embed'},p
  assert not any(k.lower().startswith('on') for k,value in v.attrs),p
for p in [ROOT/'README.md',ROOT/'PLAN.md']:
 for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text()):
  if 'E.27.1' in link:check(p,link)

captures=json.loads((R/'screenshots/evidence.json').read_text())
assert len(captures)==42
g=Page();g.feed((R/'screenshots/index.html').read_text())
for i,e in enumerate(captures):
 assert (R/'screenshots'/e['file']).exists()
 assert e['id'] in g.ids
 assert '#'+captures[(i-1)%len(captures)]['id'] in g.links
 assert '#'+captures[(i+1)%len(captures)]['id'] in g.links
 assert e['requirements'] and e['outcome'] and e['evidence']

snaps=json.loads((R/'chat/snapshots.json').read_text());messages=tools=0
for snap in snaps:
 b=snap['base'];md=(R/'chat'/(b+'.md')).read_text();ht=(R/'chat'/(b+'.html')).read_text()
 assert '# E.27.1 conversation' in md and 'Tool activity' in md
 records=[json.loads(line) for line in (R/'chat'/(b+'.jsonl')).read_text().splitlines()]
 for rec in records:
  if rec['type']=='message':
   messages+=1;assert rec['role'] in ('user','assistant')
   assert html.escape(rec['text']) in ht
   assert rec['text'].strip()[:40] in md
  else:tools+=1
 assert (R/'chat'/(b+'-tools.md')).exists() and (R/'chat'/(b+'-tools.html')).exists()

deck=R/'sprint_E.27.1_increment_demo.pptx'
receipt=R/'tests/deck-validation-review-3.json'
if receipt.exists():
 result=json.loads(receipt.read_text());assert hashlib.sha256(deck.read_bytes()).hexdigest()==result['finalSha256']
with zipfile.ZipFile(deck) as z:
 slides=[n for n in z.namelist() if re.fullmatch('ppt/slides/slide[0-9]+.xml',n)]
 notes=[n for n in z.namelist() if re.fullmatch('ppt/notesSlides/notesSlide[0-9]+.xml',n)]
 assert len(slides)==len(notes)==20
 for n in notes:assert 'Sources' in z.read(n).decode()
 assert any('Courier' in z.read(n).decode() for n in slides)
 for n in slides:
  raw=z.read(n).decode()
  assert '[object Object]' not in raw
receipt={'checkedLocalLinks':count,'errors':errors,'actualWindowCaptures':len(captures),'readableSnapshotPairs':len(snaps),'messageInstancesAcrossSnapshots':messages,'toolRecordsAcrossSnapshots':tools,'slidesWithSourceNotes':20,'claimBoundary':'Artifact integrity only; neither product test gates nor fresh Oracle acceptance.'}
(R/'tests/artifact-verification.json').write_text(json.dumps(receipt,indent=2)+'\n')
for e in errors:print(*e,sep=': ')
print('Checked',count,'local links,',len(captures),'capture records,',len(snaps),'readable archive pairs and 20 slide packages;',len(errors),'link errors')
raise SystemExit(bool(errors))
