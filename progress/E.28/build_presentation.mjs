import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {Presentation, PresentationFile} from '@oai/artifact-tool';

const root=path.resolve('progress/E.28');
const work=path.resolve('.local-apex/E.28/presentation');
const skill=process.env.PRESENTATION_SKILL_DIR;
if(!skill)throw new Error('Set PRESENTATION_SKILL_DIR to the installed presentations skill directory');
const {defineLayoutSlot,fillLayoutSlot,addSlideNumber}=await import(pathToFileURL(path.join(skill,'container_tools/native_layout_slots.mjs')));
const {resolvePresentationFont,makeNativeBulletParagraphs,makeSpeakerNotesParagraphs,finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')));
await fs.mkdir(work,{recursive:true});
const deck=Presentation.create({slideSize:{width:1280,height:720}});
const family=resolvePresentationFont({fontFamily:"Arial"});
const color={ink:'#142d4e',muted:'#455c75',blue:'#176fa6',light:'#f5f8fc',white:'#ffffff',amber:'#9b5300'};
const master=deck.masters.add('Training body');
addSlideNumber(master,{position:{left:1190,top:675,width:40,height:26},style:{typeface:family,fontSize:'11pt',color:color.muted}});
const layout=deck.layouts.add('Training evidence');layout.setParentLayoutId(master.id);
const title=defineLayoutSlot(layout,{name:'Title',type:'title',index:0,position:{left:56,top:32,width:1170,height:62},style:{typeface:family,fontSize:'32pt',bold:true,color:color.ink}});
const sub=defineLayoutSlot(layout,{name:'Subtitle',type:'subtitle',index:1,position:{left:58,top:105,width:1164,height:56},style:{typeface:family,fontSize:'17pt',color:color.muted}});
const source=defineLayoutSlot(layout,{name:'Source',type:'body',index:2,position:{left:58,top:674,width:1100,height:28},style:{typeface:family,fontSize:'10pt',color:color.muted}});
function text(s,name,value,x,y,w,h,size=21,extra={}){const t=s.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});t.text=value;t.text.style={typeface:family,fontSize:`${size}pt`,color:color.ink,insets:0,...extra};return t;}
function page(head,subtitle='',src='Source: E.28 actual execution and acceptance checklist'){let s=deck.slides.add({layoutId:layout.id});s.background.fill=color.light;fillLayoutSlot(s,title,head);fillLayoutSlot(s,sub,subtitle||' ');fillLayoutSlot(s,source,src);return s;}
function notes(s,cues,sources=['progress/E.28/sprint_E.28_requirements_evidence.md','progress/E.28/sprint_E.28_user_manual.md']){s.speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources});}
function bullets(s,values,x=68,y=206,w=1136,h=380,size=24){let t=text(s,'Body', '',x,y,w,h,size);t.text=makeNativeBulletParagraphs(values,{marginLeftPoints:25,hangingPoints:13,spaceAfterPoints:19});t.text.style={typeface:family,fontSize:`${size}pt`,color:color.ink,insets:0};return t;}
function divider(head,caption){let s=page(head,' ');s.background.fill='#e4edf7';text(s,'Section emphasis',caption,65,278,1120,180,35,{bold:true});notes(s,['Introduce this section before changing repository roles.']);return s;}
async function shot(s,file,pos,crop){const bytes=await fs.readFile(path.join(root,'screenshots',file));s.images.add({blob:bytes,contentType:'image/png',alt:file,fit:'contain',position:pos,...(crop?{crop}:{} )});let f=s.placeholders.items.find(p=>p.name==='Source');if(f)f.text='Evidence: capture '+Number.parseInt(file,10)+' in the E.28 screenshot gallery and its linked execution record';}

let s=deck.slides.add();s.background.fill=color.ink;
text(s,'Cover title','Review Foundation\ntransfers through PRs',68,150,1120,195,44,{color:color.white,bold:true});
text(s,'Cover subtitle','Sprint E.28 handover checkpoint',72,400,1100,60,25,{color:'#c6deef'});
text(s,'Cover state','Forward checks pass. Native enforcement awaits a decision.',72,490,1100,80,22,{color:'#f9ce92'});
text(s,'Cover date','7 December 2026',72,610,1000,40,17,{color:'#c6deef',italic:true});
notes(s,['This checkpoint preserves verified work. The complete two-direction receiving review remains unfinished.']);
s=page('Agenda','Follow the observed transfer, then inspect the remaining gate');
text(s,'Agenda sequence','1. Scope and native tools\n2. The forward receiving PR\n3. Native merge enforcement\n4. Reverse transfer and remaining work',72,220,1120,330,28);
notes(s,['Explain which sections show actual execution and which identify the continuation.']);
divider('Scope and native tools','Review the same SQL selections before they enter main');
s=page('Native tools own selection, review and execution','Plain SQL fixtures continue the accepted Foundation training example');
for(const [x,head,body] of [[65,'Git','Select attributed commits\nPreserve source history'],[475,'GitHub','Review receiving PRs\nRun and enforce checks'],[885,'Oracle','Install fresh fixtures\nAssert receiver behavior']]){
text(s,head+' heading',head,x,224,340,65,28,{bold:true});text(s,head+' responsibility',body,x,323,340,140,21);
}
text(s,'Scope limit','E.29 owns the APEX deployment. SQLcl PROJECT processing is outside this SQL fixture exercise.',70,540,1140,100,23);
notes(s,['GitHub Actions remains visible as the native workflow. Python helpers assert evidence and do not schedule or merge a hidden pipeline.']);
divider('The forward receiving PR','One whitespace correction from 1.x to 2.x');
s=page('Start the receiving branch at its main baseline','Fetch partner main and select the original whitespace correction');
text(s,'Native selection commands','git switch -c receive/trim-name 82b4c07\ngit fetch partner main\ngit cherry-pick -x 1c12d62\ngit diff 82b4c07 HEAD -- sql',70,220,1140,240,23,{typeface:'Courier'});
text(s,'Acquire source','The manual supplies both clone URLs and the partner remote. The source trailer records the full original SHA.',70,518,1130,110,22);
notes(s,['Use the complete acquisition commands in the manual. This receiving branch has already been created and pushed. Inspect it without duplicating the PR.'],['progress/E.28/sprint_E.28_user_manual.md#2-receive-the-single-whitespace-fix']);
s=page('The actual PR changes one return expression','PR #1 targets 2.x main with one attributed receiving commit');
s.images.add({blob:await fs.readFile(path.join(work,'diff.png')),contentType:'image/png',alt:'Actual forward PR SQL diff crop',fit:'contain',position:{left:55,top:205,width:1170,height:310}});
text(s,'Diff result',"Input ' World ' now produces 'Hello World'.",70,564,1130,65,26);
notes(s,['Open Files changed live, then Commits to inspect the -x source trailer. The image crops the original application capture for readable SQL.'],['progress/E.28/screenshots/02-forward-pr-exact-diff.png','progress/E.28/tests/forward-pr-initial.json']);
s=page('The native receiving check passes','GitHub runs the temporary merge candidate in a fresh Oracle service');
s.images.add({blob:await fs.readFile(path.join(work,'check.png')),contentType:'image/png',alt:'Actual succeeded receiving fixture check',fit:'contain',position:{left:55,top:210,width:1170,height:260}});
text(s,'Identity distinction','GitHub attaches the check to the PR head. Its execution log records the tested merge candidate.',70,530,1130,110,24);
notes(s,['Open Checks and the recorded TESTED_CANDIDATE. A successful check alone does not establish that the account enforces it.'],['progress/E.28/tests/forward-hosted-initial.log','progress/E.28/screenshots/03-forward-native-check-passed.png']);
s=page('Local Oracle checks support the receiving review','Developer and maintainer responsibilities run under delegated YOLO authority');
bullets(s,['Fresh owned schema passes common, 2.x and whitespace assertions.','Checks cover rollback, retained data and settings, history/detail creation and invalid-template refusal.','Cleanup drops the owned schema and temporary files.','The review records source, base and candidate identities. Independent-person approval is not claimed.'],68,200,1140,430,23);
notes(s,['Show the retained developer log markers and the actual PR evidence comment. Explain the first DBMS_OUTPUT collection fix and successful repeat.'],['progress/E.28/tests/forward-developer.log','progress/E.28/tests/forward-developer-cleanup.log','https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1#issuecomment-7497016246']);
divider('Native merge enforcement','The account plan prevents the required private-repository gate');
s=page('GitHub warns that private protection is unenforced','Both classic protection and an active ruleset returned HTTP 403');
s.images.add({blob:await fs.readFile(path.join(work,'gate.png')),contentType:'image/png',alt:'Actual GitHub private protection warning',fit:'contain',position:{left:55,top:220,width:1170,height:220}});
text(s,'Recovery decision','Authorize public visibility for the two audited synthetic E.28 labs, or enable an eligible private-repository plan.',70,492,1130,140,25);
notes(s,['No rule or merge bypass substitutes for GitHub enforcement. The Product Owner question is pending. No visibility change or purchase has occurred.'],['progress/E.28/sprint_E.28_blockers.md','progress/E.28/screenshots/04-private-protection-unenforced.png']);
divider('Reverse transfer and remaining work','Carry verified receiving revisions into E.29 after both merges');
s=page('The reverse selection remains pending','Continue from the actual forward merge when the native gate is available');
text(s,'Ordered reverse changes','1. Define the shared greeting limit\n2. Use that limit in the formatter\n3. Install the prerequisite before its caller',70,210,1130,240,27);
text(s,'Excluded source change','Leave diagnostics on 2.x. Record the actual replayed source SHAs and both resulting main revisions for E.29.',70,520,1130,120,23);
notes(s,['The three original source SHAs and excluded diagnostic SHA are preserved in the manual. No reverse PR or merge is claimed.'],['progress/E.28/sprint_E.28_user_manual.md#4-receive-the-ordered-dependent-changes-back']);
s=page('PBI-131 remains under construction','A resumable checkpoint preserves the verified evidence and exact remaining work');
bullets(s,['Verified: forward PR diff, attributed selection, local and hosted Oracle checks.','Still required: native blocked merge and recovery, both merges and reverse fixture qualification.','A2 passes. Development regressions pass. A3 and ordered B2/B3 remain pending.','Finish the manual, published modes and live handover after both actual transfer outcomes exist.'],68,198,1140,430,22);
notes(s,['Do not describe preparation commits or passing subsets as sprint closure. PLAN remains Progress and no Product Owner acceptance is invented.'],['progress/E.28/sprint_E.28_requirements_evidence.md','progress/E.28/sprint_E.28_blockers.md']);
s=page('Questions','Inspect the actual forward result and choose how to enable the required gate');
text(s,'Closing question','May the two synthetic E.28 labs become public,\nor will the account enable private protection?',70,246,1130,180,31,{bold:true});
text(s,'Closing state','The existing PR remains open. Work resumes on the same recorded histories.',70,555,1130,85,23,{color:color.amber});
notes(s,['Record the Product Owner’s actual response when supplied. No response or satisfaction is inferred.']);
for(let i=0;i<deck.slides.items.length;i++){
const png=await deck.export({slide:deck.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(work,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));
}
const candidate=path.join(work,'candidate.pptx');await (await PresentationFile.exportPptx(deck)).save(candidate);
const result=await finalizePresentation({workspaceDir:path.resolve('.'),candidatePath:candidate,finalPath:path.join(work,'validated-checkpoint-2.pptx'),pythonExecutable:process.env.RUNTIME_PYTHON,integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],fontPolicy:{basis:'user_request',families:[family,'Courier'],requestQuote:'Use Courier for directory trees, command listings and code blocks in this project’s PPTX decks.'},verifyArtifactToolImport:true,receiptPath:path.join(root,'tests/deck-validation-checkpoint-2.json')});
await fs.copyFile(path.join(work,'validated-checkpoint-2.pptx'),path.join(root,'sprint_E.28_increment_demo.pptx'));
console.log('Rendered and finalized',deck.slides.items.length,'checkpoint slides');
