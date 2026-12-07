"""Build an offline gallery from actual direct application captures."""
from pathlib import Path
import html,json
from PIL import Image
root=Path(__file__).parent/'screenshots';root.mkdir(exist_ok=True)
entries=[('01-receiver-empty-start.png','Receiver starting state','The isolated GitHub window shows the empty sprint-owned 1.x repository before fixture preparation.','R1','../sprint_E.28_setup.md'),('02-forward-pr-exact-diff.png','Forward receiving PR diff','One receiving commit changes only the formatter return expression to trim the name. The PR targets main. This image supports diff review, not merge or check enforcement.','R1, R3','../tests/forward-pr-initial.json')]
existing={r[0] for r in entries}
extra=root/'additional.json'
if extra.exists():entries += [tuple(x) for x in json.loads(extra.read_text()) if x[0] not in existing]
style='body{max-width:1160px;margin:2rem auto;padding:0 1rem;font:18px/1.6 system-ui;color:#17364e;background:#f8fafc}nav{background:white;padding:.7rem;position:sticky;top:0}img{max-width:100%;height:auto}.thumbs{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1rem}.thumbs img{width:100%;border:1px solid #abc}article{padding:1rem;margin:2rem 0;background:white;scroll-margin-top:5rem}figcaption{font-size:1rem}a{color:#05679a}'
body='<h1>E.28 application evidence</h1><p>Actual isolated application-window captures in execution order. Open images at full resolution to inspect details. No mock UI is included.</p><nav><a href="../sprint_E.28_handover.md">Handover</a> · <a href="../sprint_E.28_increment_demo.md">Demonstration</a> · <a href="../sprint_E.28_requirements_evidence.md">Requirements</a> · <a href="index.md">Evidence index</a></nav><section class="thumbs">'
md=['# E.28 screenshot evidence','', '[HTML gallery](index.html) · [Requirements](../sprint_E.28_requirements_evidence.md)','']
for i,(file,title,outcome,req,evidence) in enumerate(entries,1):
 im=Image.open(root/file);im.thumbnail((560,420));im.save(root/(Path(file).stem+'-thumb.png'))
 body+=f'<a href="#capture-{i}"><img src="{Path(file).stem}-thumb.png" alt="{html.escape(title)}"><br>{i}. {html.escape(title)}</a>'
body+='</section>'
for i,(file,title,outcome,req,evidence) in enumerate(entries,1):
 nav=(f'<a href="#capture-{i-1}">Previous</a> · ' if i>1 else '')+'<a href="#top">Overview</a>'+(f' · <a href="#capture-{i+1}">Next</a>' if i<len(entries) else '')
 body+=f'<article id="capture-{i}"><h2>{i}. {html.escape(title)}</h2><p>{nav}</p><figure><a href="{file}"><img loading="lazy" src="{file}" alt="{html.escape(title)}"></a><figcaption>{html.escape(outcome)} Requirements {req}. <a href="{evidence}">Execution evidence</a> · <a href="{file}">Full resolution</a></figcaption></figure></article>'
 md += [f'## {i}. {title}','',f'[Capture]({file}) · Requirements {req} · [Execution evidence]({evidence})','',outcome,'']
(root/'index.html').write_text('<!doctype html><html lang="en" id="top"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>E.28 screenshot gallery</title><style>'+style+'</style>'+body+'</html>')
(root/'index.md').write_text('\n'.join(md))
print('Built gallery for',len(entries),'actual application captures')
