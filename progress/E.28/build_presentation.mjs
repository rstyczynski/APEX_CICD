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
text(s,'Cover subtitle','Sprint E.28 receiving review handover',72,400,1100,60,25,{color:'#c6deef'});
text(s,'Cover state','Both receiving PRs merged after native Oracle checks.',72,490,1100,80,22,{color:'#f9ce92'});
text(s,'Cover date','7 December 2026',72,610,1000,40,17,{color:'#c6deef',italic:true});
notes(s,['Both receiving paths and same-PR refusal/recovery have actual execution evidence.']);
s=page('Agenda','Follow the receiving selections, enforced recovery and both results');
text(s,'Agenda sequence','1. Scope and native tools\n2. The forward receiving PR\n3. Native merge enforcement\n4. Reverse transfer and handoff',72,220,1120,330,28);
notes(s,['Follow the actual execution and identify its exact source, candidate and merged revisions.']);
divider('Scope and native tools','Review the same SQL selections before they enter main');
s=page('Native tools own selection, review and execution','Plain SQL fixtures continue the accepted Foundation training example');
for(const [x,head,body] of [[65,'Git','Select attributed commits\nPreserve source history'],[475,'GitHub','Review receiving PRs\nRun and enforce checks'],[885,'Oracle','Install fresh fixtures\nAssert receiver behavior']]){
text(s,head+' heading',head,x,224,340,65,28,{bold:true});text(s,head+' responsibility',body,x,323,340,140,21);
}
text(s,'Scope limit','E.29 owns the APEX deployment. SQLcl PROJECT processing is outside this SQL fixture exercise.',70,540,1140,100,23);
notes(s,['GitHub Actions remains visible as the native workflow. Python helpers assert evidence and do not schedule or merge a hidden pipeline.']);
divider('The forward receiving PR','One whitespace correction from 1.x to 2.x');
s=page('Start the receiving branch at its main baseline','Fetch the training tags and select the original whitespace correction');
text(s,'Native selection commands',"git fetch --no-tags origin tag training/e28/trim-base\ngit fetch --no-tags partner tag training/e28/trim\ngit switch -c receive/trim-name training/e28/trim-base\ngit cherry-pick -x training/e28/trim\ngit diff training/e28/trim-base HEAD -- sql",70,220,1140,240,23,{typeface:'Courier'});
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
divider('Native merge enforcement','A failed Oracle assertion prevents the receiving merge');
s=page('A failing required check prevents merge','The same forward PR recovers after an exact patch restoration');
s.images.add({blob:await fs.readFile(path.join(work,'failure.png')),contentType:'image/png',alt:'Actual failing required check and disabled merge',fit:'contain',position:{left:55,top:200,width:1170,height:210}});
text(s,'Failure result','rtrim leaves leading whitespace. Oracle raises -20210.\nGitHub refuses the merge with HTTP 405.',70,444,1130,90,23);
text(s,'Recovery result','Restore trim, repeat Oracle checks and refresh review.\nForward receiving PR #1 merges after run 47932644630.',70,548,1130,100,23);
notes(s,['Show actual historical failure run 47932151921 and HTTP refusal. Public lab capability resolved the earlier restriction externally. Strict protection includes administrators. No bypass occurred.'],['progress/E.28/tests/forward-blocked-merge.log','progress/E.28/tests/forward-recovered-hosted.log','progress/E.28/screenshots/17-native-failed-check-merge-disabled.png','progress/E.28/screenshots/19-forward-native-merge-completed.png']);
divider('Reverse transfer and handoff','Carry verified receiving revisions into E.29 after both merges');
s=page('Three ordered picks leave diagnostics on 2.x','The actual VS Code replay matches the receiving PR tree');
s.images.add({blob:await fs.readFile(path.join(work,'reverse.png')),contentType:'image/png',alt:'Actual three graphical reverse picks and excluded diagnostic history',fit:'contain',position:{left:55,top:200,width:1170,height:350}});
text(s,'Reverse result','Define limit, call limit, install prerequisite first.\nReverse receiving PR #1 passes Oracle boundaries at 80 and 81 characters.',70,570,1130,85,22);
notes(s,['Open the receiving PR diff and review, then show merged main. Use training/e28/limit, training/e28/formatter and training/e28/install. Exclude diagnostics from source PR #2. A separate local graphical replay does not create another remote PR.'],['progress/E.28/tests/transfers.json','progress/E.28/tests/vscode-reverse-rehearsal.json','progress/E.28/screenshots/25-vscode-reverse-three-picks.png']);
s=page('Qualification covers both exact receiving merges','PBI-131 delivers the receiving review lesson');
bullets(s,['A2: pinned Git selection and wrong-identity refusal pass.','A3: native PR/check provenance and fresh Oracle checks pass for both merges.','B2: four scoped unit regressions pass. B3: bridge and separate-window Oracle regressions pass.','Manual, screenshot gallery and both published modes connect to the actual receiving evidence.'],68,198,1140,430,23);
notes(s,['Separate synthetic assertion tests from real Git and live Oracle behavior. The test record supplies exact gate selectors and timestamped logs. E.29 and E.30 are planned later work, with no new PBI created.'],['progress/E.28/sprint_E.28_tests.md','progress/E.28/sprint_E.28_requirements_evidence.md']);
s=page('Questions','Continue from the reviewed receiving revisions in E.29');
text(s,'Closing result','1.x receiving merge: PR #1\n2.x receiving merge: PR #1\n2.x source preparation: PR #2',70,240,1130,185,29,{typeface:'Courier',bold:true});
text(s,'Closing state','The manual and evidence identify every reviewed candidate.\nE.29 owns the APEX page transfer and deployment.',70,518,1130,100,23);
notes(s,['Invite questions and a repeat of any step. No Product Owner reaction or independent-person approval is invented.'],['progress/E.28/sprint_E.28_handover.md','progress/E.28/tests/transfers.json']);
for(let i=0;i<deck.slides.items.length;i++){
const png=await deck.export({slide:deck.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(work,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));
}
const candidate=path.join(work,'candidate.pptx');await (await PresentationFile.exportPptx(deck)).save(candidate);
const result=await finalizePresentation({workspaceDir:path.resolve('.'),candidatePath:candidate,finalPath:path.join(work,'validated-completed-v2.pptx'),pythonExecutable:process.env.RUNTIME_PYTHON,integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],fontPolicy:{basis:'user_request',families:[family,'Courier'],requestQuote:'Use Courier for directory trees, command listings and code blocks in this project’s PPTX decks.'},verifyArtifactToolImport:true,receiptPath:path.join(root,'tests/deck-validation-final-v2.json')});
await fs.copyFile(path.join(work,'validated-completed-v2.pptx'),path.join(root,'sprint_E.28_increment_demo.pptx'));
console.log('Rendered and finalized',deck.slides.items.length,'handover slides');
