"""Build an offline gallery from actual capture metadata; never create UI evidence."""
from pathlib import Path
import html,json
ROOT=Path(__file__).parent/'screenshots';rows=json.loads((ROOT/'captures.json').read_text());esc=lambda x:html.escape(str(x),quote=True)
nav='<nav><a href="../sprint_E.32_handover.md">Handover</a> · <a href="../sprint_E.32_increment_demo.md">Walkthrough</a> · <a href="capture-gap.md">Capture limitations</a></nav>'
body='<h1>E.32 actual interaction captures</h1>'+nav+'<p>Execution order. Captures support the linked observations; native test records establish functional outcomes. No missing UI state is reconstructed.</p><div class="overview">'
for i,r in enumerate(rows):
 assert (ROOT/r['file']).is_file();body+=f'<a href="#capture-{i}"><img src="{esc(r.get("preview",r["file"]))}" alt="{esc(r["scenario"])}"><span>{i+1}. {esc(r["scenario"])}</span></a>'
body+='</div>'
md=['# E.32 screenshot evidence index','','[Offline gallery](index.html) · [Capture gaps](capture-gap.md)','']
for i,r in enumerate(rows):
 before=(i-1)%len(rows);after=(i+1)%len(rows)
 body+=f'<section id="capture-{i}"><h2>{i+1}. {esc(r["scenario"])}</h2><p>{esc(r["observed"])}</p><p>Requirements {esc(r["requirement"])} · <a href="{esc(r["evidence"])}">Execution evidence</a> · <a href="../sprint_E.32_requirements_evidence.md">Requirement checklist</a></p><a href="{esc(r["file"])}"><img class="full" src="{esc(r.get("preview",r["file"]))}" alt="{esc(r["scenario"])}"></a><p><a href="#capture-{before}">Previous</a> · <a href="#capture-{after}">Next</a> · <a href="{esc(r["file"])}">Full resolution</a> · <a href="#">Thumbnail overview</a></p></section>'
 md+=['## '+str(i+1)+'. '+r['scenario'],'',r['observed'],'','Requirements '+r['requirement']+'. [Image]('+r['file']+') · [Evidence]('+r['evidence']+')','']
(ROOT/'index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>E.32 screenshots</title><style>body{font:18px/1.6 system-ui;max-width:1180px;margin:32px auto;padding:0 20px;color:#18324b;background:#f7f9fc}.overview{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px}.overview img{width:100%;height:auto}.overview span{display:block}section{margin:40px 0;border-top:2px solid #d5e0eb}.full{display:block;width:100%;height:auto}nav{background:white;padding:10px}a{color:#165b96}</style><body>'+body+'</body></html>\n');(ROOT/'index.md').write_text('\n'.join(md).rstrip()+'\n')
print('Built offline gallery for',len(rows),'actual captures')
