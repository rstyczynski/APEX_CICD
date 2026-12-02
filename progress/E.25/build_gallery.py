"""Build offline gallery from actual viewport-cropped application-window captures."""
import html,json
from pathlib import Path
R=Path(__file__).parent;S=R/'screenshots'
entries=[
('e25-00-connection-error.png','Connection failure','Owned ORDS clone initially returns HTTP 571. Native log identifies a missing wallet password secret.','S5 / R102','../tests/ords-private-wallet-repair.log'),
('e25-01-recovered-login.png','Recovered application login','Native secret setup repairs the owned pool and the real application login renders. No credentials entered in this capture.','S5 / R102','../tests/ords-private-wallet-repair.log'),
('e25-02-baseline-form.png','Baseline authenticated form','E24_USER reaches the owned E25PDB greeting form before replay deployment. E24 names identify the reused fixture.','S2 / R102','../tests/owned-pdb-clone.log'),
('e25-03-builder-login.png','Private developer login','Actual App Builder workspace sign-in starting state for the owned clone. No credential values captured.','S1/S5 / R102','../tests/builder-user-provision.log'),
('e25-04-builder-application.png','Same logical application','App Builder lists application 812103 and its existing pages in E24_TARGET_APP on the isolated E.25 endpoint.','R99/R100','../mixed-staging-result.md'),
('e25-05-builder-start.png','Classic author starting state','Page Designer shows the baseline Secure greetings title before the classic Hello contribution.','R99 / S1','../tests/mixed-classic-export.log'),
('e25-06-builder-title-edit.png','Classic Hello title edit','The developer changes the title to E25 Hello classic contribution. The field clips its final characters visually; native captured source retains the exact full value.','R99 / S1','../tests/mixed-native-limitation.json'),
('e25-07-builder-saved.png','Classic edit saved','Native Changes saved notification and edited title. Subsequent classic PROJECT capture and independent stage/verify retain this contribution.','R99 / S1','../tests/mixed-classic-stage-verify.log')]
extra=S/'additional-captures.json'
if extra.exists():entries += [tuple(v) for v in json.loads(extra.read_text())]
items=[];parts=['# E.25 screenshot evidence index','','Actual native Chrome application-window captures, cropped to viewport/content to remove browser chrome and transient session tokens. Captures document observed UI only; linked native/Oracle checks establish function. Source metadata and exact chronology are in the chat tool timeline. [Gallery](index.html), [requirements](../requirements-evidence.md), [story selection](../story-selection.md).','']
for i,(name,title,observed,requirement,evidence) in enumerate(entries):
 assert (S/name).exists(),name
 row={'file':name,'title':title,'observed':observed,'requirement':requirement,'evidence':evidence};items.append(row)
 parts += [f'## {i+1}. {title}','',f'[{name}]({name}) — {observed}',f'Requirement/story: {requirement}. [Execution/functional record]({evidence}).','']
(S/'evidence-index.md').write_text('\n'.join(parts));(S/'captures.json').write_text(json.dumps(items,indent=2)+'\n')
e=lambda s:html.escape(s,quote=True)
thumbs=''.join(f'<a href="#capture-{i}" class="thumb"><img src="{e(v[0])}" alt="{e(v[1])}"><span>{i+1}. {e(v[1])}</span></a>' for i,v in enumerate(entries))
groups=[('Preparation and recovery',0,3),('Classic Builder contribution',3,8),('APEXlang runtime replay',8,len(entries))]
grouped=''.join('<section><h2>'+e(label)+'</h2><div class="overview">'+''.join(f'<a href="#capture-{i}" class="thumb"><img src="{e(entries[i][0])}" alt="{e(entries[i][1])}"><span>{i+1}. {e(entries[i][1])}</span></a>' for i in range(start,end))+'</div></section>' for label,start,end in groups)
cards=''.join(f'<article id="capture-{i}"><h2>{i+1}. {e(title)}</h2><p>{e(obs)}</p><p>{e(req)} · <a href="{e(ev)}">Execution/functional record</a> · <a href="{e(name)}">Open full-resolution image</a></p><nav><a href="#capture-{max(0,i-1)}">Previous</a> · <a href="#overview">Overview</a> · <a href="#capture-{min(len(entries)-1,i+1)}">Next</a></nav><a href="{e(name)}"><img class="full" src="{e(name)}" alt="{e(title)}"></a></article>' for i,(name,title,obs,req,ev) in enumerate(entries))
(S/'index.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>E.25 application evidence gallery</title><style>body{font:18px/1.5 system-ui;color:#16263d;background:#f7f9fc;margin:2rem auto;max-width:1800px;padding:0 1rem}a{color:#075ca1}nav{padding:.5rem;background:white}.overview{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1rem}.thumb img{width:100%;height:160px;object-fit:contain;background:white}.thumb span{display:block}.full{display:block;max-width:100%;height:auto;margin:1rem auto}article{scroll-margin-top:1rem;padding:1rem 0 2rem;border-top:2px solid #aac2d9}article p{max-width:1100px}</style><h1>E.25 application evidence gallery</h1><p>Actual isolated App Builder/runtime interactions in execution order. Screenshots support the linked observations and functional checks. <a href="evidence-index.md">Evidence index</a> · <a href="../requirements-evidence.md">Requirements</a> · <a href="../story-selection.md">Story selection</a></p><h2>Capture overview</h2><p>Preparation and recovery: 1–3. Classic Builder contribution: 4–8. APEXlang runtime replay: 9–16. Within each scenario captures follow execution order.</p><div id="overview">'''+grouped+'</div>'+cards+'</html>')
print('Built offline gallery:',len(entries),'actual captures')
if __name__=='__main__':pass
