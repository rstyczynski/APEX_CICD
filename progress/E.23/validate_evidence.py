"""Check E.23 delivery integrity and readable archive boundaries, without runtime product claims."""
from pathlib import Path
from html.parser import HTMLParser
import collections,datetime,hashlib,json,re,zipfile
R=Path(__file__).resolve().parent
class Tags(HTMLParser):
 def __init__(self):super().__init__();self.tags=[]
 def handle_starttag(self,t,a):self.tags.append(t)
report={'checkedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':[]}
def check(name,condition,proof):
 report['checks'].append({'name':name,'passed':bool(condition),'proof':proof})
 if not condition:raise AssertionError(name)
text=(R.parents[1]/'docs/apexlang-investigation.md').read_text()
check('Twelve dedicated use-case assessments',set(map(int,re.findall(r'^### UC-(\d+) ',text,re.M)))==set(range(1,13)),'Dedicated UC-1 through UC-12 headings; semantic SRS mapping reviewed separately.')
ops=['Init and config','Export','Stage','Verify','Release','Gen-artifact','Deploy']
check('All native lifecycle sections',all('### '+x+'\n' in text for x in ops),'Seven operation sections, including both init and config.')
receipt=json.loads((R/'tests/deck-validation-2.json').read_text());data=(R/'sprint_E.23_increment_demo.pptx').read_bytes()
check('Final deck matches validated bytes',hashlib.sha256(data).hexdigest()==receipt['finalSha256'],'SHA-256 equals finalizer receipt.')
with zipfile.ZipFile(R/'sprint_E.23_increment_demo.pptx') as z:
 slides=[n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+.xml',n)]
 check('Deck has 22 slides',len(slides)==22,'Native PPTX package slide parts.')
 check('Slide text editable',all('<a:t>' in z.read(n).decode() for n in slides),'Each slide has native text. Four screenshot excerpts remain raster evidence.')
for folder in [R/'screenshots',R/'chat']:
 for f in folder.rglob('*.html'):
  p=Tags();p.feed(f.read_text());check('No executable transcript/gallery scripts: '+str(f.relative_to(R)),'script' not in p.tags,'Parsed actual HTML tags; transcript code stays escaped content.')
for e in json.loads((R/'chat/snapshots.json').read_text()):
 b=R/'chat'/e['base']
 for ext in ['.md','.html','-tools.md','-tools.html','.jsonl']:check('Paired archive '+b.name+ext,Path(str(b)+ext).is_file(),'Timestamp/thread basename matches.')
 records=[json.loads(l)for l in Path(str(b)+'.jsonl').read_text().splitlines()]
 check('Archive contains message/tool records only: '+b.name,all(x.get('type')in ['message','call','result']for x in records),'Reasoning and state/accounting records excluded.')
 check('Readable conversation labels: '+b.name,'## User' in Path(str(b)+'.md').read_text() and '## Assistant' in Path(str(b)+'.md').read_text(),'Actual conversation separated from linked tool files.')
report['passed']=all(x['passed']for x in report['checks'])
(R/'tests/evidence-integrity.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS:',len(report['checks']),'evidence checks. These establish document/package/archive integrity, not APEXlang runtime behavior.')
