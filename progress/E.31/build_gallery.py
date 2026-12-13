"""Build the offline gallery from actual capture metadata; never create UI evidence."""
from pathlib import Path
import html
import json
r=Path(__file__).resolve().parent/'screenshots'
r.mkdir(exist_ok=True)
p=r/'captures.json'
if not p.exists():p.write_text('[]\n')
captures=json.loads(p.read_text())
esc=lambda value:html.escape(str(value),quote=True)
style='body{max-width:1280px;margin:2em auto;padding:0 1.2em;font:18px/1.6 system-ui;color:#162d48;background:#f6f8fc}nav{background:#fff;padding:.8em;position:sticky;top:0;z-index:1}a{color:#145c94}.overview{display:flex;flex-wrap:wrap;gap:1em}.overview a{width:280px}.overview img{width:100%;height:160px;object-fit:contain;background:#e6edf7}figure{margin:2em 0;padding:1em;background:white;scroll-margin-top:5em}figure img{display:block;width:100%;height:auto}figcaption{margin-top:.7em}h2{font-size:1.5em}.gap{border-left:5px solid #a96200;padding:1em;background:#fff2dc}'
body='<h1>E.31 application screenshot gallery</h1><nav><a href="../sprint_E.31_handover.md">Handover</a> · <a href="../sprint_E.31_increment_demo.md">Walkthrough</a> · <a href="../sprint_E.31_requirements_evidence.md">Requirements/evidence</a> · <a href="../chat/index.html">Conversation archive</a></nav>'
if not captures:
 body+='<section class="gap"><h2>Application captures pending</h2><p>No image is presented as execution evidence. Browser control reported an unavailable browser access host. Native SQL/HTTP results are separate functional evidence.</p><p><a href="capture-gap.md">Capture attempt and limitation</a></p></section>'
else:
 body+='<p><a href="capture-gap.md">Earlier unavailable captures and the later native recovery</a>. Original browser captures retain their recorded execution times. Later user-provided Podman Desktop captures have unknown capture times and appear in supplied scenario order.</p>'
 body+='<h2>Thumbnail overview in execution order</h2><div class="overview">'
 for i,c in enumerate(captures):body+=f'<a href="#capture-{i+1}"><img src="{esc(c["file"])}" alt="{esc(c["interaction"])}">{i+1}. {esc(c["interaction"])}</a>'
 body+='</div>'
 for i,c in enumerate(captures):
  prev=(i-1)%len(captures)+1;nxt=(i+1)%len(captures)+1
  body+=f'<figure id="capture-{i+1}"><h2>{i+1}. {esc(c["interaction"])}</h2><a href="{esc(c["file"])}" target="_blank" rel="noopener"><img src="{esc(c["file"])}" alt="{esc(c["interaction"])}"></a><figcaption><strong>Observed:</strong> {esc(c["observed"])}<br><strong>Requirements:</strong> {esc(c["requirements"])}<br><a href="{esc(c["evidence"])}">Associated execution evidence</a> · <a href="{esc(c["file"])}">Full resolution</a></figcaption><p><a href="#capture-{prev}">Previous</a> · <a href="#capture-{nxt}">Next</a> · <a href="#top">Overview</a></p></figure>'
(r/'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>E.31 screenshot gallery</title><style>'+style+'</style></head><body id="top">'+body+'</body></html>')
(r/'index.md').write_text('# E.31 screenshots\n\n[Offline gallery](index.html)\n\n'+('\n\n'.join(f'{i+1}. [{c["interaction"]}]({c["file"]}) — {c["observed"]}. Requirements: {c["requirements"]}. [Evidence]({c["evidence"]})' for i,c in enumerate(captures)) if captures else 'No captures available yet. [Recorded limitation](capture-gap.md).')+'\n')
print('Built offline gallery for '+str(len(captures))+' actual captures.')
