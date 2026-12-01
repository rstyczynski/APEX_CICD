from pathlib import Path
import html,json
root=Path(__file__).parent/'screenshots'
captures=json.loads((root/'captures.json').read_text());esc=html.escape
parts=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>E.21 screenshot gallery</title><style>body{font:18px/1.5 system-ui;max-width:1462px;margin:2em auto;padding:1em;background:#f6f8fc;color:#16304a}nav{display:flex;gap:1em;flex-wrap:wrap}nav img{width:260px;border:1px solid #bdc9da}figure{margin:2em 0;padding:1em;background:white}figure img{max-width:100%;height:auto}a{color:#075ca8}figcaption{max-width:1000px}article{scroll-margin-top:1em}</style><h1>E.21 actual application captures</h1><p>Chronological screenshots support observations. Functional checks remain in the <a href="../sprint_E.21_tests.md">test record</a>. <a href="evidence-index.md">Evidence index</a> · <a href="../chat/index.html">Conversation archive</a></p><nav aria-label="Thumbnail overview">']
for i,c in enumerate(captures):parts.append(f'<a href="#capture-{i}"><img src="{esc(c["file"])}" alt="{esc(c["title"])}"><br>{i+1}. {esc(c["title"])}</a>')
parts.append('</nav>');previous=None
for i,c in enumerate(captures):
 if previous!=c['scenario']:parts.append('<h2>'+esc(c['scenario'])+'</h2>');previous=c['scenario']
 parts.append(f'<article id="capture-{i}"><figure><h3>{esc(c["title"])}</h3><p><a href="#capture-{max(0,i-1)}">Previous</a> · <a href="#capture-{min(len(captures)-1,i+1)}">Next</a> · <a href="{esc(c["file"])}">Full resolution</a></p><a href="{esc(c["file"])}"><img src="{esc(c["file"])}" alt="{esc(c["caption"])}"></a><figcaption><p>{esc(c["caption"])}</p><p><strong>Observed:</strong> {esc(c["outcome"])}</p><p><a href="../../../BACKLOG.md#pbi-089-provide-apxtest-for-single-change-and-bulk-test-verification">{esc(c["requirements"])}</a> · <a href="{esc(c["evidence"])}">Associated execution evidence</a></p></figcaption></figure></article>')
parts.append('</html>');(root/'index.html').write_text(''.join(parts))
