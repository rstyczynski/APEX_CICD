"""Offline gallery of actual captured viewports and deterministic framed derivatives."""
from pathlib import Path
from PIL import Image
import html,json
S=Path(__file__).parent;D=S/'screenshots'
images=sorted((p for p in D.glob('*.png') if '-framed' not in p.stem),key=lambda p:p.stat().st_mtime_ns)
entries=[]
for p in images:
 phase,author,feature,state=p.stem.rsplit('-',3)
 receipt=S/'tests'/f'browser-{phase}-{author}-{feature}.json'
 r=json.loads(receipt.read_text()) if receipt.exists() else {}
 title=f'{phase}: {"target" if author=="i" else "author "+author.upper()} / feature {feature.upper()}'
 caption='Blank authentication screen before entering temporary private credentials.' if state=='login' else 'After Sign In: '+r.get('observed','Capture retained for error investigation. See execution record.')
 framed=p
 if state=='result':
  framed=p.with_stem(p.stem+'-framed');im=Image.open(p);im.crop((0,0,min(720,im.width),min(180,im.height))).save(framed)
 entries.append((p,framed,title,caption,receipt))
body=['<!doctype html><meta charset="utf-8"><title>E.20 screenshot gallery</title><style>body{font:18px/1.5 system-ui;max-width:1280px;margin:2em auto;padding:0 1em;color:#142e4b;background:#f7f9fd}nav{background:white;padding:.8em;position:sticky;top:0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1em}.grid img{width:100%;height:130px;object-fit:contain;background:#fff}section{margin:3em 0;scroll-margin-top:5em;border-top:2px solid #cbd9ed}section img{width:100%;height:auto;background:white}a{color:#1258a0}</style><nav><a href="#overview">Overview</a> · <a href="evidence-index.md">Evidence index</a> · <a href="../sprint_E.20_checklist.md">Requirements</a> · <a href="../sprint_E.20_increment_demo.md">Walkthrough</a></nav><h1>E.20 actual application captures</h1><p>Capture order follows execution. Full viewport originals remain available. Result derivatives frame the original top-left 720 × 180 pixels without changing content. Login captures contain no entered credentials. R1/R5/R6: real APEX observations support and do not replace native database checks.</p><div id="overview" class="grid">']
for i,(p,f,t,c,r) in enumerate(entries):body.append(f'<a href="#capture-{i}"><img src="{f.name}" alt="{html.escape(t)}">{i+1}. {html.escape(t)}</a>')
body.append('</div>');md=['# E.20 screenshot evidence index','','Actual viewport captures, ordered by capture time. Framed derivatives retain the application header and complete observed result. No mock screens. [Gallery](index.html) and [requirement checklist](../sprint_E.20_checklist.md) own navigation and acceptance mapping.','']
for i,(p,f,t,c,r) in enumerate(entries):
 links=f'<a href="{p.name}">Full-resolution viewport</a>'
 if f!=p:links+=f' · <a href="{f.name}">Framed result</a>'
 if r.exists():links+=f' · <a href="../tests/{r.name}">Functional observation</a>'
 if i==0 or entries[i-1][2]!=t:body.append('<h2>Scenario: '+html.escape(t)+'</h2>')
 body.append(f'<section id="capture-{i}"><h3>{i+1}. {html.escape(t)}</h3><p>{html.escape(c)}</p><p><a href="../sprint_E.20_checklist.md">R1/R5/R6</a> · {links}</p><a href="{p.name}"><img src="{f.name}" alt="{html.escape(c)}"></a><p><a href="#capture-{max(0,i-1)}">Previous</a> · <a href="#overview">Overview</a> · <a href="#capture-{min(len(entries)-1,i+1)}">Next</a></p></section>')
 md.extend([f'## {i+1}. {t}','',c,'',f'[Original]({p.name})'+(f' · [Framed]({f.name})' if f!=p else '')+(f' · [Execution observation](../tests/{r.name})' if r.exists() else '')+' · Requirements R1/R5/R6.',''])
(D/'index.html').write_text('\n'.join(body));(D/'evidence-index.md').write_text('\n'.join(md));print(f'Indexed {len(entries)} actual viewports with local navigation and evidence links')
