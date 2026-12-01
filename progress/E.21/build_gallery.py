from pathlib import Path
import html
root=Path(__file__).parent/'screenshots'
images=sorted(root.glob('*.png'))
parts=['<!doctype html><meta charset="utf-8"><title>E.21 screenshot gallery</title><style>body{font:18px/1.5 system-ui;max-width:1462px;margin:2em auto;padding:1em;background:#f6f8fc;color:#16304a}nav{display:flex;gap:1em;flex-wrap:wrap}nav img{width:220px;border:1px solid #bdc9da}figure{margin:2em 0;padding:1em;background:white}figure img{width:100%;height:auto}a{color:#075ca8}</style><h1>E.21 actual application captures</h1><p>Chronological screenshots support observations; functional checks remain in the <a href="../sprint_E.21_tests.md">test record</a>. <a href="evidence-index.md">Evidence index and requirement links</a>.</p><nav>']
for i,p in enumerate(images):parts.append(f'<a href="#capture-{i}"><img src="{p.name}" alt="{html.escape(p.stem)}"><br>{html.escape(p.stem)}</a>')
parts.append('</nav>')
for i,p in enumerate(images):
 parts.append(f'<figure id="capture-{i}"><h2>{html.escape(p.stem.replace("-"," "))}</h2><p><a href="#capture-{max(0,i-1)}">Previous</a> · <a href="#capture-{min(len(images)-1,i+1)}">Next</a> · <a href="{p.name}">Full resolution</a> · <a href="evidence-index.md">Caption, observed outcome and evidence</a></p><a href="{p.name}"><img src="{p.name}" alt="{html.escape(p.stem)}"></a></figure>')
(root/'index.html').write_text(''.join(parts))
