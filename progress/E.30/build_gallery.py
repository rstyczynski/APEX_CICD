"""Build the offline gallery from the reviewed capture ledger."""
from pathlib import Path
import html,json
r=Path(__file__).parent/'screenshots';items=json.loads((r/'captures.json').read_text());h=html.escape
s='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>E.30 execution gallery</title><style>body{font:18px/1.5 system-ui;max-width:1180px;margin:auto;padding:2rem;color:#172131}img{max-width:100%;height:auto}.overview{display:flex;flex-wrap:wrap;gap:1rem}.overview a{width:260px}nav{padding:1rem;background:#edf2f7}article{margin:3rem 0;border-top:2px solid #d5dfe9;padding-top:1rem}a{color:#145bae}figure{margin:0}figcaption{padding:1rem 0}</style><h1>E.30 execution gallery</h1><p>Real observations in capture order. Preparation-rehearsal captures are labeled separately in the manual. A later repeat does not record an earlier action. Open full resolution to inspect exact values.</p><nav class="overview">'''
for i,x in enumerate(items):s+=f'<a href="#capture-{i}"><img loading="lazy" src="{h(x["file"])}" alt="{h(x["caption"])}"><br>{i+1}. {h(x["caption"])}</a>'
s+='</nav>'
for i,x in enumerate(items):
 group=x.get('group','Execution')
 if i==0 or group!=items[i-1].get('group','Execution'):s+=f'<h2 class="scenario">{h(group)}</h2>'
 s+=f'<article id="capture-{i}"><h2>{i+1}. {h(x["caption"])}</h2><p>{h(x["observed"])}</p><p><a href="../sprint_E.30_requirements_evidence.md">{h(x["requirement"])}</a> · <a href="{h(x["record"])}">Execution record</a></p><figure><a href="{h(x["file"])}"><img loading="lazy" src="{h(x["file"])}" alt="{h(x["caption"])}"></a><figcaption>{h(x.get("framing","Direct target application window capture."))}</figcaption></figure><nav><a href="#capture-{max(0,i-1)}">Previous</a> · <a href="#capture-{min(len(items)-1,i+1)}">Next</a> · <a href="{h(x["file"])}">Full resolution</a> · <a href="#top">Overview</a></nav></article>'
s=s.replace('<h1>','<h1 id="top">',1);(r/'index.html').write_text(s+'</html>\n');(r/'index.md').write_text('# E.30 screenshot index\n\n[Offline gallery](index.html).\n\n'+'\n'.join(f'- [{x["caption"]}]({x["file"]}) — {x["observed"]} Requirement {x["requirement"]}; [record]({x["record"]}).' for x in items)+'\n')
