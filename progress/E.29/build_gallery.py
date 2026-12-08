"""Build the offline gallery using only registered, existing real captures."""
from pathlib import Path
import html,json,re
ROOT=Path(__file__).resolve().parent
folder=ROOT/'screenshots'
captures=json.loads((folder/'captures.json').read_text())
seen=set();groups={}
for c in captures:
 assert re.fullmatch(r'[a-z0-9-]+',c['id']) and c['id'] not in seen;seen.add(c['id'])
 image=(folder/c['file']).resolve();assert image.is_relative_to(folder.resolve()) and image.is_file()
 assert Path(c['file']).name == c['file'],'Capture images must use this gallery folder'
 assert image.suffix.lower() in ('.png','.jpg','.jpeg','.webp')
 for link in c['evidence']:
  assert (folder/link['href'].split('#')[0]).resolve().is_file()
 for name in ['scenario','caption','observed','requirements','captured_at']:
  assert c[name],name
 groups.setdefault(c['scenario'],[]).append(c)
e=html.escape
cards=[]
for group,items in groups.items():
 cards.append('<section><h2>'+e(group)+'</h2><div class="thumbnails">')
 for c in items:
  cards.append('<a class="thumbnail" id="'+e(c['id'])+'" href="#'+e(c['id'])+'"><img loading="lazy" src="'+e(c['file'])+'" alt="'+e(c['caption'])+'"><span>'+e(c['caption'])+'</span></a>')
 cards.append('</div></section>')
gaps=[
 ('Baseline Home and Greeting history','R29-2 / R29-5: actual baseline app829004 is prepared with Create greeting and one original row. Browser viewport observation/capture remains missing.','../tests/visual-baseline-final-observe.log','Prepared visual baseline metadata'),
 ('Source selection and receiving review','R29-1 / R29-5: real source/review/check evidence exists, but graphical replay and captures remain missing.','../tests/page-review.md','Receiving review'),
 ('Updated control and exact persisted greeting','R29-2 / R29-5: submit through Save partner greeting, refresh history and verify exact Hello E29 World review once actual browser access returns.','../tests/qualified-browser-choices.log','Prepared distinct choices; no submission'),
 ('Separate windows and recovery','R29-3 / R29-4 / R29-5: live native/Oracle behavior passes; requested application-window illustrations remain missing.','../sprint_E.29_tests.md','Actual functional observations'),
 ('Manual, gallery and presentation inspection','R29-5 / R29-6: browser mode switching and gallery/image navigation need actual visible testing; slide renders were inspected separately.','../sprint_E.29_remaining_requirements.md','Remaining acceptance and alternatives')]
gaphtml=''.join('<section class="gap"><h2>'+str(i)+'. '+e(h)+'</h2><p>'+e(t)+'</p><a href="'+e(link)+'">'+e(label)+'</a></section>' for i,(h,t,link,label) in enumerate(gaps,1))
page='''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>E.29 application evidence gallery</title>
<style>
body{font:18px/1.6 system-ui;max-width:1120px;margin:2rem auto;padding:0 1rem;color:#203047;background:#f8fafc}
nav{display:flex;gap:1em;flex-wrap:wrap}a{color:#075ca8}section{background:white;border:1px solid #ccd7e4;padding:1.5em;margin:1.5em 0;border-radius:12px}
button{padding:.6em 1em;font:inherit}.gap{border-left:6px solid #ae6410}small{display:block}.thumbnails{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem}
.thumbnail{display:block}.thumbnail img{display:block;width:100%;height:auto}.thumbnail span{display:block}figure{margin:1rem 0}#capture-image{display:block;width:100%;height:auto}#capture-evidence{display:flex;gap:1em;flex-wrap:wrap}[hidden]{display:none!important}
</style></head><body>
<nav><a href="../sprint_E.29_user_manual.html">Manual</a><a href="index.md">Evidence index</a><a href="../sprint_E.29_requirements_evidence.md">Requirements</a><a href="../sprint_E.29_handover.md">Handover</a><a href="../sprint_E.29_increment_demo.md">Demonstration</a><a href="#overview">Thumbnail overview</a></nav>
<h1>E.29 application evidence gallery</h1>
<p id="coverage">__COVERAGE__</p>
<section id="viewer" hidden aria-label="Selected actual capture">
<nav aria-label="Screenshot navigation"><button id="previous" disabled>Previous</button><button id="next" disabled>Next</button><a id="full-size">Open full-resolution image</a><span id="position" aria-live="polite"></span></nav>
<h2 id="capture-title"></h2><figure><img id="capture-image" alt=""><figcaption id="capture-caption"></figcaption></figure><p id="capture-observed"></p><p id="capture-requirements"></p><small id="capture-time"></small><nav id="capture-evidence" aria-label="Related evidence"></nav>
</section>
<div id="overview">__CARDS__</div>
<div id="gaps">__GAPS__</div>
<script>
const captures = __CAPTURES__;
const viewer = document.getElementById('viewer');
const previous = document.getElementById('previous');
const next = document.getElementById('next');
let current = -1;
function showCapture() {
  const id = decodeURIComponent(location.hash.slice(1));
  current = captures.findIndex(c => c.id === id);
  viewer.hidden = current < 0;
  if (current < 0) return;
  const capture = captures[current];
  document.getElementById('capture-title').textContent = capture.caption;
  const img = document.getElementById('capture-image');
  img.src = capture.file; img.alt = capture.caption;
  document.getElementById('full-size').href = capture.file;
  document.getElementById('capture-caption').textContent = capture.scenario;
  document.getElementById('capture-observed').textContent = capture.observed;
  document.getElementById('capture-requirements').textContent = 'Requirements: ' + capture.requirements;
  document.getElementById('capture-time').textContent = 'Captured: ' + capture.captured_at;
  const links = document.getElementById('capture-evidence');
  links.replaceChildren();
  capture.evidence.forEach(record => {
    const link = document.createElement('a'); link.href = record.href; link.textContent = record.label; links.append(link);
  });
  document.getElementById('position').textContent = (current+1) + ' / ' + captures.length;
  previous.disabled = current === 0;
  next.disabled = current === captures.length - 1;
  viewer.scrollIntoView({block:'start'});
}
previous.addEventListener('click', () => { if (current > 0) location.hash = captures[current-1].id; });
next.addEventListener('click', () => { if (current >= 0 && current+1 < captures.length) location.hash = captures[current+1].id; });
window.addEventListener('hashchange', showCapture);
showCapture();
</script></body></html>
'''
coverage=(str(len(captures))+' actual captures, grouped in execution order. Open a thumbnail to inspect its full context and related evidence.') if captures else 'No application captures are available: supported browser/native window access fails. This page records evidence gaps and contains no mock application images. Image navigation remains unverified until real captures are registered and inspected.'
serialized=json.dumps(captures,ensure_ascii=False).replace('<','\\u003c')
page=page.replace('__COVERAGE__',e(coverage)).replace('__CARDS__',''.join(cards)).replace('__GAPS__',gaphtml).replace('__CAPTURES__',serialized)
(folder/'index.html').write_text(page)
print('Built offline gallery with',len(captures),'actual captures; empty state is not image-navigation acceptance')
