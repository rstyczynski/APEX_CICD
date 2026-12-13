"""Render the plain browser observation record as local, escaped HTML evidence."""
from pathlib import Path
import html
import re
root=Path(__file__).resolve().parent
source=root/'tests/browser-interactions.md'
body='<nav><a href="../screenshots/index.html">Screenshot gallery</a> · <a href="../sprint_E.31_handover.md">Handover</a> · <a href="browser-interactions.md">Markdown source</a></nav>'
for block in source.read_text().split('\n\n'):
    if block.startswith('#'):
        line,*rest=block.splitlines();level=len(line)-len(line.lstrip('#'));title=line[level:].strip()
        slug=re.sub(r'[^\w\s-]','',title.lower()).replace(' ','-')
        body+=f'<h{level} id="{slug}">{html.escape(title)}</h{level}>'
        if rest:body+='<p>'+html.escape('\n'.join(rest))+'</p>'
    else:body+='<p style="white-space:pre-wrap">'+html.escape(block)+'</p>'
(root/'tests/browser-interactions.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>E.31 browser observations</title><style>body{max-width:1100px;margin:2em auto;padding:0 1em;font:18px/1.6 system-ui;color:#162d48}nav{background:#eef2f8;padding:1em}h2{scroll-margin-top:1em}</style><body>'+body+'</body></html>')
print('Rendered actual browser observation record; no simulated UI.')
