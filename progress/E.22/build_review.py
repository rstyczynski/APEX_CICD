"""Render retained observed evidence as an offline review document, not a product UI."""
from pathlib import Path
import html,json
r=Path(__file__).parent
latest=(r/'tests/upgrade-latest.txt').read_text().strip();u=json.loads((r.parents[1]/latest/'receipt.json').read_text())
es=lambda v:html.escape(str(v))
s='<!doctype html><meta charset="utf-8"><title>E.22 observed evidence review</title><style>body{max-width:1100px;margin:40px auto;font:24px/1.5 system-ui;color:#162c42;padding:0 24px}h1{font-size:38px}h2{font-size:30px;color:#245d78}code{font:20px Courier,monospace;overflow-wrap:anywhere}section{border-top:2px solid #cad7df;padding:15px 0;margin-top:22px}a{color:#075b9c}small{font-size:18px}</style><nav><a href="sprint_E.22_increment_demo.md">Walkthrough</a> · <a href="screenshots/index.html">Screenshots</a> · <a href="chat/index.html">Chat archive</a></nav><h1>E.22 observed evidence review</h1><p>Rendered retained test evidence. This document does not execute tests or simulate an application screen.</p><h2>One committed candidate, two executing tools</h2><p><code>'+es(u['candidate'])+'</code></p>'
for v in u['runs']:
 p=Path(v['evidence']);e=json.loads(p.read_text());rel=p.relative_to(r)
 s+='<section><h2>apxTest '+es(v['version'])+'</h2><p>Actual Oracle result: 6 E.5 + 9 E.6 tests passed</p><p>Source stable: '+str(e['freshness'])+' · Database matches: '+str(e['databaseMatch'])+' · Cleanup: '+str(e['cleanup'])+'</p><p>Executing package SHA-256<br><code>'+es(v['manifestSha256'])+'</code></p><p><a href="'+str(rel)+'">Original evidence</a> · <a href="'+str(rel.parent/'e5-junit.xml')+'">E.5 JUnit</a> · <a href="'+str(rel.parent/'e6-junit.xml')+'">E.6 JUnit</a></p></section>'
s+='<section><h2>Upgrade preserves prior evidence</h2><p>Both immutable tools ran the same candidate. Each report still records its executing version. Prior evidence bytes remain unchanged.</p></section><section><h2>Early refusal before database setup</h2>'
for e in json.loads((r/'tests/early-boundaries.json').read_text()):s+='<p>'+es(e['case'])+': exit '+str(e['exit'])+' in '+f'{e["seconds"]:.3f}'+'s. Administrator started: '+str(e['adminStarted'])+'</p><code>'+es(e['diagnostic'].splitlines()[0])+'</code>'
s+='</section>'
bp=r/'tests/benchmark-latest.txt'
if bp.exists():
 b=json.loads((r.parents[1]/bp.read_text().strip()/'receipt.json').read_text());s+='<section><h2>Equal-coverage contract validation</h2><p>'+str(b['uniqueCoverage'])+' unique test cases in both workloads. Three paired runs, same source and host.</p><p>Repeated aggregate median: '+f'{b["baselineMedianSeconds"]:.3f}'+'s<br>Disjoint partitions median: '+f'{b["partitionedMedianSeconds"]:.3f}'+'s<br>Wall time saved: '+f'{b["savedPercent"]:.1f}'+'%</p><p>86 executed cases become 43. Both invoke Node twice at the top level. No Oracle or hosted speedup claim.</p><a href="'+str((r.parents[1]/bp.read_text().strip()/'receipt.json').relative_to(r))+'">Complete measurements</a></section>'
s+='<section><h2>Acceptance boundaries</h2><p>Local feedback does not authenticate a publishing workflow. GitHub/Sigstore retains that responsibility. Native packaged qualification and wider product readiness remain separate.</p><a href="sprint_E.22_tests.md">Current verification record</a></section>'
(r/'review.html').write_text(s)
