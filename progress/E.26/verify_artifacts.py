"""Inspect exported artifacts, without treating them as native delivery acceptance."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib,html,json,re,zipfile,subprocess
R=Path(__file__).parent
class View(HTMLParser):
 def __init__(self):super().__init__();self.tags=[];self.attrs=[]
 def handle_starttag(self,t,a):self.tags.append(t);self.attrs.extend(a)
snaps=json.loads((R/'chat/snapshots.json').read_text());messages=tools=0
for s in snaps:
 b=s['base'];md=(R/'chat'/(b+'.md')).read_text();ht=(R/'chat'/(b+'.html')).read_text()
 assert '# E.26 conversation' in md and 'Tool activity' in md and 'Snapshot index' in ht
 assert 'This archive is not claimed complete' in md
 assert (R/'chat'/(b+'-tools.md')).exists() and (R/'chat'/(b+'-tools.html')).exists()
 records=[json.loads(line) for line in (R/'chat'/(b+'.jsonl')).read_text().splitlines()]
 for r in records:
  if r['type']=='message':
   assert r['role'] in ['user','assistant'];messages+=1
   assert html.escape(r['text']) in ht,'Readable HTML did not preserve actual message text'
   assert r['text'].strip()[:40] in md,'Readable Markdown did not preserve message text'
  else:tools+=1
for p in (R/'chat').glob('*.html'):
 v=View();v.feed(p.read_text());assert not set(v.tags)&{'script','iframe','object','embed'},p
 assert not any(k.lower().startswith('on') for k,value in v.attrs),p
 # Tool results/commands are text; their script tags cannot become active DOM.
for p in (R/'screenshots').glob('*.png'):
 assert p.stat().st_size>1000
for p in Path('progress/backlog/PBI-104').glob('*.md'):assert p.is_symlink() and p.exists()
ppt=R/'sprint_E.26_increment_demo.pptx';receipt=json.loads((R/'tests/deck-validation-3.json').read_text())
assert hashlib.sha256(ppt.read_bytes()).hexdigest()==receipt['finalSha256']
with zipfile.ZipFile(ppt) as z:
 assert len([n for n in z.namelist() if re.fullmatch('ppt/slides/slide[0-9]+.xml',n)])==18
 assert len([n for n in z.namelist() if re.fullmatch('ppt/notesSlides/notesSlide[0-9]+.xml',n)])==18
assert not subprocess.check_output(['git','-C','sprint-work/E.26','status','--porcelain'],text=True).strip()
plan=Path('PLAN.md').read_text();assert len(re.findall(r'^Status: Progress$',plan,re.M))==1
assert 'Status: Progress' in plan.split('## Sprint E.26',1)[1]
result={'snapshotsVerified':len(snaps),'messageInstancesVerifiedAcrossSnapshots':messages,'toolRecordsAcrossSnapshots':tools,'htmlRecordedMarkupEscaped':True,'pptxReceiptAndNotesMatch':True,'nativeCheckoutUnmodified':True,'claimBoundary':'Artifact integrity/readability/security checks only. PBI-104 and native integration qualification remain unmet.'}
(R/'tests/artifact-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print('Verified',len(snaps),'readable snapshot pairs, separate tools, escaping, PPTX receipt/notes, traceability and unchanged native source')
