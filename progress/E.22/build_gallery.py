"""Build local screenshot navigation; sources are direct native-app captures."""
from pathlib import Path
import html,json
from PIL import Image
r=Path(__file__).parent/'screenshots';(r/'thumbs').mkdir(exist_ok=True)
items=[
('01-native-qualification-start.png','Hosted native qualification','Started the actual E.22 native workflow','GitHub shows candidate b9aa266 and qualification in progress. This is a starting state, not a passing receipt.','T5/H2','../sprint_E.22_tests.md'),
('02-native-step-execution.png','Hosted native qualification','Opened the qualify job','The live job shows checksum-pinned Oracle image download and subsequent native setup steps.','T5/H2','../sprint_E.22_tests.md'),
('03-two-version-retained-evidence.png','Retained native evidence inspection','Opened the offline evidence review','The retained0.2.0 run shows fifteen passing native tests, source/database/cleanup true and executing manifest hash. Only0.2.0 is visible in this first framing. This is document inspection, not a product execution screen.','V1/V2','../tests/upgrade-latest.txt'),
('04-original-e5-native-junit.png','Retained native evidence inspection','Followed E.5 JUnit from the review','Chrome opens the actual native XML: six tests, zero failures/errors/disabled and named test assertions.','V2/T5','../tests/upgrade-latest.txt'),
('05-upgraded-evidence-and-early-refusals.png','Retained native evidence inspection','Scrolled the review to early refusals','The recorded hidden-source and candidate-policy refusals precede administrator execution. The upgraded heading is above this viewport.','T3','../tests/early-boundaries.json'),
('06-upgraded-version-native-evidence.png','Retained native evidence inspection','Found the upgraded0.2.1 heading','At80% browser zoom,0.2.0 identity and the beginning of0.2.1 outcomes are visible. This framing preserves the record context.','V2','../tests/upgrade-latest.txt'),
('07-both-executing-package-identities.png','Retained native evidence inspection','Scrolled to the upgraded package digest','The complete0.2.1 result and package digest appear with the previous run digest above. The0.2.0 heading is above this viewport.','V2','../tests/upgrade-latest.txt'),
]
extra=r/'extra-captures.json'
if extra.exists():items+=json.loads(extra.read_text())
es=lambda v:html.escape(str(v),quote=True)
css='html{scroll-padding-top:7rem}article{scroll-margin-top:7rem}body{margin:2rem auto;max-width:1280px;padding:0 1rem;font:18px/1.5 system-ui;color:#183149;background:#f7f9fc}a{color:#075b9c}nav{background:white;padding:1rem;position:sticky;top:0;z-index:2}article{padding:1rem 0 3rem;border-top:2px solid #cad7e0}figure{margin:0}figure img{max-width:100%;height:auto}.overview{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px}.overview img{width:100%;height:180px;object-fit:contain;background:white}figcaption{padding:1rem 0}code{overflow-wrap:anywhere}'
s='<!doctype html><meta charset="utf-8"><title>E.22 screenshot gallery</title><style>'+css+'</style><nav><a href="#overview">Thumbnails</a> · <a href="../sprint_E.22_increment_demo.md">Walkthrough</a> · <a href="../sprint_E.22_handover.md">Handover</a> · <a href="index.md">Evidence index</a></nav><h1>E.22 screenshot gallery</h1><p>Direct native Chrome application captures, in interaction order. Cropped views preserve relevant application context. Original full-window captures remain available. Record views show retained evidence and do not replace functional execution.</p><p>Capture limitation: browser integration host unavailable. Native Chrome access worked. Terminal UI access was denied by the tool safety boundary, so CLI execution remains in exact logs rather than invented terminal captures.</p><h2 id="overview">Thumbnail overview</h2><div class="overview">'
md=['# E.22 screenshot evidence index','','[Offline gallery](index.html) · [Walkthrough](../sprint_E.22_increment_demo.md) · [Tests](../sprint_E.22_tests.md)','','Direct native Chrome application captures in interaction order. Original window captures are retained. The Terminal safety denial prevents CLI UI screenshots; tool logs establish actual command execution. Browser host failure recovered through supported native app access. No mock application evidence.',''];group=None
for i,(file,g,action,outcome,req,evidence) in enumerate(items,1):
 p=r/file;im=Image.open(p);im.thumbnail((600,350));im.save(r/'thumbs'/file)
 s+='<a href="#capture-'+str(i)+'"><img src="thumbs/'+es(file)+'" alt="'+es(action)+'"><span>'+str(i)+'. '+es(action)+'</span></a>'
s+='</div>'
for i,(file,g,action,outcome,req,evidence) in enumerate(items,1):
 if g!=group:s+='<h2>'+es(g)+'</h2>';group=g
 prev=f'#capture-{i-1}' if i>1 else '#overview';nxt=f'#capture-{i+1}' if i<len(items) else '#overview'
 s+=f'<article id="capture-{i}"><h3>{i}. {es(action)}</h3><p><a href="{prev}">Previous</a> · <a href="{nxt}">Next</a> · <a href="{es(file)}">Full resolution</a> · <a href="originals/{es(file)}">Original application window</a></p><figure><a href="{es(file)}"><img loading="lazy" src="{es(file)}" alt="{es(action)}"></a><figcaption>{es(outcome)}</figcaption></figure><p>Requirements: <a href="../sprint_E.22_checklist.md">{es(req)}</a>. <a href="{es(evidence)}">Associated execution/evidence record</a>.</p></article>'
 md+=['## '+str(i)+'. '+action,'','['+file+']('+file+') · [original](originals/'+file+') · [evidence]('+evidence+')','',outcome+' Requirement: '+req+'.','']
(r/'index.html').write_text(s);(r/'index.md').write_text('\n'.join(md));(r/'captures.json').write_text(json.dumps([dict(image=x[0],group=x[1],action=x[2],observed=x[3],requirement=x[4],evidence=x[5]) for x in items],indent=2)+'\n')
print('Built gallery for',len(items),'actual captures')
