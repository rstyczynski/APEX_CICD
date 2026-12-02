"""Render the real research artifact and its offline screenshot gallery."""
from pathlib import Path
import html,json,re
import subprocess,os
def markdown_render(value):
 script=Path(__file__).with_name("render_markdown.mjs")
 result=subprocess.run([os.environ.get("E23_NODE","node"),str(script)],input=value,text=True,capture_output=True,check=True)
 return result.stdout
ROOT=Path(__file__).resolve().parents[2]
p=ROOT/'progress/E.23'
style='''body{max-width:1120px;margin:32px auto;padding:0 28px;background:#fafbfc;color:#142a3d;font:20px/1.6 system-ui}h1{font-size:38px;line-height:1.15}h2{font-size:30px;margin-top:55px}h3{font-size:25px}a{color:#07558a}nav{background:#e8f1f5;padding:16px;position:sticky;top:0}img{max-width:100%;height:auto}figure{margin:20px 0;padding:20px;background:white;border:1px solid #aac1ce}figcaption{font-size:18px}.thumbs{display:flex;flex-wrap:wrap;gap:15px}.thumbs a{width:30%;font-size:16px}.thumbs img{height:110px;object-fit:contain}code{background:#e5edf1;padding:2px 4px}pre{white-space:pre-wrap}section,h2,h3{scroll-margin-top:110px}'''
def page(title,body):return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+html.escape(title)+'</title><style>'+style+'</style>'+body+'</html>'
src=ROOT/'docs/apexlang-investigation.md'
# Keep all report links working from the sprint's offline reading view.
s=src.read_text()
def link(m):
 u=m[1]
 if '://' in u or u.startswith('#'):return m[0]
 from urllib.parse import urlsplit
 import os
 z=urlsplit(u);target=(src.parent/z.path).resolve()
 return ']('+os.path.relpath(target,p)+('#'+z.fragment if z.fragment else '')+')'
s=re.sub(r'\]\(([^)]+)\)',link,s)
body=markdown_render(s)
nav='<nav><a href="#finding">Finding</a> | <a href="#native-project-lifecycle">Lifecycle</a> | <a href="#use-case-assessment">Use cases</a> | <a href="#qualification-questions">Questions</a> | <a href="#recommendation">Recommendation</a> | <a href="screenshots/index.html">Gallery</a></nav>'
(p/'research.html').write_text(page('E.23 APEXlang research',nav+body))
shots=json.loads((p/'screenshots/captures.json').read_text())
body='<h1>E.23 research screenshot gallery</h1><p>Real documentation and artifact interactions in execution order. These captures support desk review, with no APEXlang runtime execution claim.</p><nav><a href="../research.html">Research reading view</a> | <a href="../sprint_E.23_increment_demo.md">Walkthrough</a> | <a href="index.md">Evidence index</a></nav><div class="thumbs">'
for i,x in enumerate(shots):body+=f'<a href="#capture-{i+1}"><img src="{x["file"]}" alt="{html.escape(x["title"])}"><br>{i+1}. {html.escape(x["title"])}</a>'
body+='</div>'
idx=['# E.23 screenshot evidence index','','Captures preserve actual UI observations. Original window captures remain available beside the focused crops. Crops remove unrelated browser tabs and enlarge relevant evidence. No mock application UI is used.','','[Offline gallery](index.html) · [Research](../../../docs/apexlang-investigation.md) · [Functional/review record](../sprint_E.23_tests.md)','','## Execution sequence','']
for i,x in enumerate(shots):
 n=i+1
 body+=f'<section id="capture-{n}"><h2>{n}. {html.escape(x["title"])}</h2><p>{html.escape(x["action"])}</p><figure><a href="{x["file"]}"><img src="{x["file"]}" alt="{html.escape(x["title"])}"></a><figcaption>{html.escape(x["result"])}</figcaption></figure><p>Requirement: {html.escape(x["requirement"])}. <a href="../requirements-evidence.md">Checklist</a>. <a href="../sprint_E.23_tests.md">Review/execution record</a>.</p><p><a href="{x["file"]}">Open full resolution</a> | <a href="#capture-{n-1 if n>1 else len(shots)}">Previous</a> | <a href="#capture-{n+1 if n<len(shots) else 1}">Next</a> | <a href="#">Overview</a></p></section>'
 idx += [f'### {n}. {x["title"]}','',f'Action: {x["action"]} Observed: {x["result"]} Requirement: {x["requirement"]}. [Full image]({x["file"]}); [review record](../sprint_E.23_tests.md).','']
(p/'screenshots/index.html').write_text(page('E.23 screenshot gallery',body))
(p/'screenshots/index.md').write_text('\n'.join(idx))
print('Rendered research.html and gallery:',len(shots),'captures')
