"""Static source/link/JavaScript checks; this does not attest browser interaction."""
from pathlib import Path
from html.parser import HTMLParser
from functools import cache
from urllib.parse import urlsplit,unquote
import re,subprocess,json,datetime,tempfile,os
ROOT=Path(__file__).resolve().parents[2];SPRINT=Path(__file__).resolve().parent
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.links=[];self.ids=set();self.scripts=[];self.script=None;self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'):self.ids.add(a['id'])
  for key in ('href','src'):
   if a.get(key):self.links.append(a[key])
  if tag=='script':
   assert not a.get('src'),'External JavaScript dependency';self.script=''
 def handle_data(self,s):
  if self.script is not None:self.script+=s
 def handle_endtag(self,tag):
  if tag=='script' and self.script is not None:self.scripts.append(self.script);self.script=None
errors=[];count=0
files=[p for p in SPRINT.rglob('*') if p.is_file() and p.suffix in ('.md','.html') and 'chat' not in p.parts]
# Archive HTML links are authored navigation. Literal historical requests/tools
# remain escaped content, not links to be interpreted as current instructions.
files.extend((SPRINT/'chat').glob('*.html'))
@cache
def ids(p):
 if p.suffix=='.html':return Page(p.read_text()).ids
 headings = re.findall(r'^#+\s+(.+)$', p.read_text(), re.M)
 anchors = set()
 for heading in headings:
  explicit = re.search(r'\{#([\w-]+)(?:\s+[^}]*)?\}\s*$', heading)
  anchors.add(explicit[1] if explicit else re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-'))
 return anchors
for p in files:
 s=p.read_text();links=Page(s).links if p.suffix=='.html' else re.findall(r'(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)',s)
 for link in links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  q=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve();count+=1
  if not q.exists():errors.append(f'{p.relative_to(ROOT)}: missing {link}');continue
  if u.fragment and q.suffix in ('.html','.md') and unquote(u.fragment) not in ids(q):errors.append(f'{p.relative_to(ROOT)}: missing fragment {link}')
# Full displayed SQL is generated from the exact executable source, before use.
lesson=(SPRINT/'sprint_E.29_lesson.md').read_text();manual=(SPRINT/'sprint_E.29_user_manual.md').read_text()
bash_blocks = re.findall(r"^`{3}bash\n(.*?)^`{3}[ 	]*$", lesson, re.M | re.S)
for block in bash_blocks:
    assert not re.search(r"(?:^|[/\s])(?:native|prepare_replay|cleanup_target)\.py\b", block), (
        "Learner Oracle steps must invoke SQLcl or SQL*Plus directly"
    )
    subprocess.run(['bash', '-n'], input=block, text=True, check=True, capture_output=True)

sql_directories={'SQL':SPRINT/'tests','PROJECT_SQL':ROOT/'sprint-work/E.29','TRAINING_SQL':ROOT/'docs/training/scripts'}
sql_expansions=re.findall(r'\{\{(SQL|PROJECT_SQL|TRAINING_SQL):([^}]+)\}\}',lesson)
for kind,name in sql_expansions:
 p=sql_directories[kind]/name
 assert '```sql\n'+p.read_text().rstrip()+'\n```' in manual,name
assert manual in (SPRINT/'sprint_E.29_increment_demo.md').read_text(),'Standalone walkthrough lacks complete operating sequence'
page=Page((SPRINT/'sprint_E.29_user_manual.html').read_text())
assert '?mode=cli' in manual and '?mode=vscode' in manual
assert 'data-mode="cli"' in (SPRINT/'manual-mode.html').read_text()
node=os.environ.get('RUNTIME_NODE','node')
gallery=Page((SPRINT/'screenshots/index.html').read_text())
prepared=ROOT/'.local-apex/e29/pages/repo_interchange_e29'
prepared_scripts=[]
for path in [prepared/'index.html',prepared/'screenshots/index.html']:
 if path.is_file():prepared_scripts.extend(Page(path.read_text()).scripts)
with tempfile.TemporaryDirectory(prefix='e29-js-') as tmp:
 for i,s in enumerate(page.scripts+gallery.scripts+prepared_scripts):
  f=Path(tmp)/f'script-{i}.js';f.write_text(s);subprocess.run([node,'--check',str(f)],check=True,capture_output=True)
assert not errors,'\n'.join(errors)
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'static_links_checked':count,'documents_checked':len(files),'manual_sql_expansions':len(sql_expansions),'learner_bash_blocks_checked':len(bash_blocks),'embedded_javascript_blocks_syntax_checked':len(page.scripts)+len(gallery.scripts)+len(prepared_scripts),'prepared_pages_javascript_blocks':len(prepared_scripts),'static_checks':'PASS','browser_render_mode_navigation_capture_and_submission':'NOT ASSESSED BY STATIC VALIDATOR; actual evidence in browser-results.json and manual-gallery-ui.md'}
(SPRINT/'tests/document-static-check.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS static links, fragments, SQL synchronization, standalone sequence and JavaScript syntax; actual browser evidence is separate')
