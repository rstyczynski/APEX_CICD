import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {Presentation, PresentationFile} from '@oai/artifact-tool';

const root=path.resolve('progress/E.29');
const work=path.resolve('.local-apex/e29/presentation');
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
function page(head,subtitle='',src='Source: E.29 actual native Oracle and browser execution'){let s=deck.slides.add({layoutId:layout.id});s.background.fill=color.light;fillLayoutSlot(s,title,head);fillLayoutSlot(s,sub,subtitle||' ');fillLayoutSlot(s,source,src);return s;}
function notes(s,cues,sources=['progress/E.29/sprint_E.29_requirements_evidence.md','progress/E.29/sprint_E.29_user_manual.md']){s.speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources});}
function bullets(s,values,x=68,y=206,w=1136,h=380,size=24){let t=text(s,'Body', '',x,y,w,h,size);t.text=makeNativeBulletParagraphs(values,{marginLeftPoints:25,hangingPoints:13,spaceAfterPoints:19});t.text.style={typeface:family,fontSize:`${size}pt`,color:color.ink,insets:0};return t;}
function divider(head,caption){let s=page(head,' ');s.background.fill='#e4edf7';text(s,'Section emphasis',caption,65,278,1120,180,35,{bold:true});notes(s,['Introduce this section before changing repository roles.']);return s;}

let s=deck.slides.add();s.background.fill=color.ink;
text(s,'Cover title','Transfer the page\nand migrate Foundation',68,150,1120,195,44,{color:color.white,bold:true});
text(s,'Cover subtitle','Sprint E.29 handover',72,400,1100,60,25,{color:'#c6deef'});
text(s,'Cover state','Native delivery, migration and exact browser readback are verified.',72,490,1100,90,22,{color:'#f9ce92'});
text(s,'Cover date','8 December 2026',72,610,1000,40,17,{color:'#c6deef',italic:true});
notes(s,['This handover presents actual browser/native execution and bounded retained migration evidence. No unreceived Product Owner feedback or independent-person approval is claimed.']);
s=page('Agenda','Receiving page, actual Foundation transition and preserved application state');
text(s,'Agenda sequence','1. Receiving page and native checks\n2. Foundation and separate consumer windows\n3. Preservation and handover',72,220,1120,330,28);
notes(s,['The manual gives the complete SQL before each invocation, with shared CLI and VS Code checkpoints.']);
divider('Receiving page and native checks','One actual Home-page update enters receiving main');
s=page('Native tools retain their delivery responsibilities','The actual root APEX application runs in an isolated task-owned schema');
for(const [x,head,body] of [[65,'Git / GitHub','Attributed source picks → PR\nCurrent Oracle checks → merge'],[475,'SQLcl PROJECT','Native source → dist → ZIP\nMapped ZIP → target deployment'],[885,'Oracle / APEX','Legacy + template callers\nShared preserved history']]){
text(s,head+' heading',head,x,224,340,65,25,{bold:true});text(s,head+' responsibility',body,x,323,340,170,20);
}
text(s,'Architecture limit','Small helpers pin one invocation or compare bytes. GitHub Actions sequences the visible job; no custom deployment controller is introduced.',70,540,1140,100,22);
notes(s,['All components are required for this replay. Per-consumer gates limit the maintenance window. The template API and insert trigger maintain the new representation alongside original history.'],['progress/E.29/sprint_E.29_design.md','sprint-work/E.29/receiving.yml']);
s=page('Rehearse the same attributed page selection','Use new disposable clones; the existing sprint PR is already merged');
text(s,'Selection commands',"git clone https://github.com/rstyczynski/APEX_CICD_E.29.git 1x\ngit -C 1x remote add partner \\\n  https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git\ngit -C 1x fetch --no-tags origin tag training/e29/page-base\ngit -C 1x fetch --no-tags partner tag training/e29/page\ngit -C 1x switch -c rehearse-page training/e29/page-base\ngit -C 1x cherry-pick -x training/e29/page",65,215,1150,310,19,{typeface:'Courier'});
text(s,'Selection result','Fresh-clone src tree matches training/e29/page-pick. Inspect the source trailer and diff before reviewing the native candidate.',70,550,1130,100,22);
notes(s,['Manual chapters 1–2 establish the working directory and both mode routes. CLI and native VS Code source selection are independently verified; no duplicate remote PR is published.'],['progress/E.29/tests/cli-page-replay.log']);
s=page('Graphical replay preserves source attribution','Native Git Amend records the original SHA after a graphical cherry-pick','Source: native VS Code; graphical replay receipt and capture');
s.images.add({blob:new Uint8Array(await fs.readFile(path.join(root,'screenshots/13-vscode-source-trailer.png'))),contentType:'image/png',alt:'Actual native COMMIT_EDITMSG editor with complete source trailer',fit:'contain',position:{left:70,top:205,width:1140,height:285}});
text(s,'Replay outcome','Rehearsal source tree matches training/e29/page-pick.\nActual PR #1 remains the accepted merge; no duplicate is published.',70,525,1130,110,22);
notes(s,['Actual capture before the native Commit action. The local pick has the training/e29/page-base parent, the training/e29/page source trailer and the two expected source changes. The accepted receiving pick is tagged training/e29/page-pick.'],['progress/E.29/tests/vscode-graphical-replay.md','progress/E.29/tests/vscode-replay-verified.json','progress/E.29/screenshots/13-vscode-source-trailer.png']);
s=page('A failed native check blocks the merge','GitHub Actions sequences the visible Oracle and SQLcl PROJECT work');
bullets(s,['Initial receiving-native run fails because filter validation needs a database connection.','Strict required-check protection refuses the merge; no bypass is used.','A job-local Oracle service and GitHub secret supply the missing connection.','Run 47939948631 passes; review is refreshed before native merge.'],68,205,1140,420,23);
notes(s,['Open failed run 47939735172, merge refusal and passing run. Secrets are generated into RUNNER_TEMP and removed on every exit.'],['progress/E.29/tests/hosted-47939735172.log','progress/E.29/tests/blocked-merge.log','progress/E.29/tests/hosted-47939948631.log']);
s=page('Original Home before receiving deployment','The controlled replay begins from the actual native v1.1.3 baseline','Source: actual authenticated app829004 before native page deployment');
s.images.add({blob:new Uint8Array(await fs.readFile(path.join(root,'screenshots/original-home.png'))),contentType:'image/png',alt:'Actual original Home with Create greeting control',fit:'contain',position:{left:70,top:195,width:1140,height:366}});
text(s,'Original state','Original Greeting history contains one Hello World row. Capture precedes the receiving update.',70,585,1140,65,21);
notes(s,['This later controlled replay preserves the separately qualified migration target. Original829004 history/configuration snapshots already exist; do not recreate them.'],['progress/E.29/tests/browser-acceptance.md','progress/E.29/screenshots/original-history.png','progress/E.29/tests/visual-baseline-artifact.json']);
s=page('The receiving release exposes the updated control','Select the distinct inputs, then click Save partner greeting once','Source: actual authenticated app829004 after native v1.2.0 deployment');
s.images.add({blob:new Uint8Array(await fs.readFile(path.join(root,'screenshots/greeting-inputs.png'))),contentType:'image/png',alt:'Actual Save partner greeting control with Hello E29 and World review selected',fit:'contain',position:{left:70,top:195,width:1140,height:366}});
text(s,'Visible result','Browser title: Hello/World - partner update. The breadcrumb heading remains unchanged.',70,585,1140,65,21);
notes(s,['SQLcl PROJECT applies one APEX changeset. Ordinary reauthentication succeeds after import. One actual click reports Hello E29 World review — saved to history.'],['progress/E.29/tests/visual-page-deploy.log','progress/E.29/tests/visual-page-after.log','progress/E.29/screenshots/greeting-submitted.png']);
s=page('Refresh history to verify the exact persisted greeting','The report is reloaded without another submission','Source: actual browser history and independent Oracle readback');
s.images.add({blob:new Uint8Array(await fs.readFile(path.join(root,'screenshots/greeting-history-refreshed.png'))),contentType:'image/png',alt:'Actual refreshed history with ID21 exact new greeting and original ID1',fit:'contain',position:{left:70,top:205,width:1140,height:339}});
text(s,'Readback result','ID21 appears once. Original ID1 and both complete configuration sets remain intact.',70,580,1140,65,22);
notes(s,['The generated ID is21, not an assumed2. Independent SQL requires exactly two total rows and one exact matching browser greeting; full original row/configuration equality passes.'],['progress/E.29/tests/visual-browser-readback.log','progress/E.29/tests/browser-acceptance.md','progress/E.29/screenshots/greeting-history-refreshed.png']);
divider('Foundation and separate consumer windows','Expand the real schema and API before switching either caller');
s=page('The first caller-only experiment missed the requirement','Inherited PBI-050 requires the actual Foundation schema and API transition');
bullets(s,['The first target switched callers but had no real Foundation expansion.','Those measurements remain characterization and do not qualify acceptance.','A fresh target starts with arbitrary-text legacy behavior and no new API.','Corrective native releases add storage, trigger, backfill and typed template behavior.'],68,200,1140,430,23);
notes(s,['This was an implementation gap, not an external blocker. The corrected target preserves the first experiment instead of rewriting its evidence.'],['progress/E.29/sprint_E.29_design.md#acceptance-correction--real-foundation-schemaapi-transition','progress/E.29/tests/qualified-api-absence.log']);
s=page('Foundation 2 adds a real representation and API','The corrected baseline exposes arbitrary text; the new template implementation is absent');
bullets(s,['Partner baseline v1.1.3 installs real 1.1 legacy behavior.','Partner Foundation artifact v2.0.1 adds detail storage, trigger, API and backfill.','80 legacy greetings succeed during expansion; 84 history rows have 84 detail rows.','The new API persists Hola Mundo from actual parameter IDs; invalid templates leave no write.'],68,200,1140,430,23);
notes(s,['The earlier target 829002 run was only characterization and cannot qualify the inherited PBI-050 transition. Corrected target 829003 supplies the actual schema/API evidence.'],['progress/E.29/tests/qualified-api-absence.log','progress/E.29/tests/qualified-foundation-observe.log','progress/E.29/tests/qualified-typed-params.log']);
s=page('Deploy the selected artifact through native PROJECT','The helper passes the displayed SQL and two native positional arguments');
text(s,'Native deployment SQL',"set define on\ndefine DEFAULTS_FILE = '&1'\nproject deploy -file &2",70,220,1140,180,28,{typeface:'Courier'});
text(s,'Native inputs','Argument 1: prepared nonsecret APEX mapping file.\nArgument 2: downloaded native release ZIP.\nThe manual acquires tagged assets and shows the full invocation.',70,445,1130,150,23);
notes(s,['DEFAULTS_FILE is consumed by the native installer for APEX_APPLICATION_INSTALL mapping. Before invocation, the helper checks release/build and selected metadata, uses transient private credentials, refuses diagnostics and records redacted output. The manual displays the full SQL source and exact invocations before use.'],['progress/E.29/tests/native-deploy.sql','progress/E.29/sprint_E.29_user_manual.md#4-deploy-the-reviewed-page-and-verify-its-greeting']);
s=page('Hello switches while World keeps working','Hello artifact v2.0.0 is independently produced in the primary repository');
bullets(s,['Hello enters maintenance; its writer refuses new work. World remains active.','An interrupted uncommitted migration leaves Hello at 1.1 with no escaped journal entry.','World completes 100 writes during the recovery window.','40 more World writes span native apply: 8 see maintenance, 32 see Hello active at 2.0.'],68,200,1140,430,23);
notes(s,['Separate finite test samples from an availability guarantee. The native-overlap timestamps establish actual concurrent writes during deployment.'],['progress/E.29/tests/qualified-hello-recovery.log','progress/E.29/tests/qualified-traffic-native-hello.log','progress/E.29/tests/qualified-deploy-hello.log']);
s=page('Mixed versions operate before World migrates','Hello 2.0 template calls coexist with World 1.1 legacy calls');
text(s,'Mixed versions','Foundation 2.0\nHello 2.0  → template API\nWorld 1.1  → legacy API',72,220,1110,220,31,{typeface:'Courier'});
text(s,'Readback','Both actual callers write and read Hello World.\nEach request retains its own contract and greeting identity.',72,515,1110,110,24);
notes(s,['Open the live mixed-version log. New and legacy APIs share real preserved greeting history.'],['progress/E.29/tests/qualified-mixed-version.log']);
s=page('World switches while Hello keeps working','World artifact v2.0.0 comes from the partner repository');
bullets(s,['World enters its own window after Hello has recovered at 2.0.','Interruption rolls back World version and journal changes before native retry.','Hello completes 100 recovery-window writes and 40 native-overlap writes.','16 overlap samples see World in maintenance; 24 see it active at 2.0.'],68,200,1140,430,23);
notes(s,['Native World deployment compiles only the selected World caller and applies its cutover. Already installed Foundation expansion and Hello migration remain intact.'],['progress/E.29/tests/qualified-world-recovery.log','progress/E.29/tests/qualified-traffic-native-world.log','progress/E.29/tests/qualified-deploy-world.log']);
divider('Preservation and handover','Keep acceptance claims bounded by the observations');
s=page('Final preservation and safe repeat pass','Both consumers and Foundation are installed at 2.0.0; maintenance flags are clear');
bullets(s,['369 greeting-history rows match 369 detail representations.','368 successful request IDs each resolve to one exact persisted greeting.','All four original history rows and both configuration sets are unchanged.','Repeating native World deployment executes zero changesets and preserves counts.'],68,200,1140,430,23);
notes(s,['One original seeded row has no request ID; this explains 369 history rows versus 368 requests. SQL assertions compare full original rows/configuration and reject duplicate writes.'],['progress/E.29/tests/qualified-final-preservation.log','progress/E.29/tests/qualified-world-repeat.log','progress/E.29/tests/qualified-repeat-observe.log']);
s=page('The running migrated app shows all three contracts','Authenticated views retain the installed versions, defaults and original history','Source: actual app829003 and fresh read-only preservation checks');
s.images.add({blob:new Uint8Array(await fs.readFile(path.join(root,'screenshots/qualified-components.png'))),contentType:'image/png',alt:'Actual Installed components showing Foundation Hello World at2.0.0',fit:'contain',position:{left:70,top:205,width:1140,height:311}});
text(s,'Preserved application','Hello and World retain their defaults and blank prefixes. Original history IDs1–4 remain visible.',70,560,1140,90,22);
notes(s,['The user completed the earlier mandatory password change; no agent credential change or bypass occurred. Actual configuration reports and ascending history views are in the gallery. Fresh read-only checks preserve369 history,369 details and368 requests.'],['progress/E.29/tests/browser-acceptance.md','progress/E.29/tests/final-qualified-preservation.log','progress/E.29/tests/final-qualified-config-readonly.log','progress/E.29/screenshots/qualified-original-history.png']);
s=page('Questions','Continue from the qualifying target and immutable released inputs');
text(s,'Closing identities','Qualification: 829003 · E29_QUALIFIED\nPage replay: 829004 · E29_VISUAL\nPage v1.2.0 · Foundation v2.0.1\nHello v2.0.0 · World v2.0.0',72,230,1120,230,29,{typeface:'Courier',bold:true});
text(s,'Closing state','Page transfer and separate migration windows are verified.\nE.30 continues from the recorded native releases.',72,525,1120,100,24);
notes(s,['Use the requirement checklist and archive index for the full accessible evidence. Inspect retained results without repeating successful data-bearing SQL request IDs.'],['progress/E.29/sprint_E.29_handover.md','progress/E.29/chat/index.md']);
for(let i=0;i<deck.slides.items.length;i++){
const png=await deck.export({slide:deck.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(work,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));
}
const candidate=path.join(work,'candidate.pptx');await (await PresentationFile.exportPptx(deck)).save(candidate);
const result=await finalizePresentation({workspaceDir:path.resolve('.'),candidatePath:candidate,finalPath:path.join(work,'output/validated-handover-v6.pptx'),pythonExecutable:process.env.RUNTIME_PYTHON,integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],fontPolicy:{basis:'user_request',families:[family,'Courier'],requestQuote:'Use Courier for directory trees, command listings and code blocks in this project’s PPTX decks.'},verifyArtifactToolImport:true,receiptPath:path.join(root,'tests/deck-validation-handover-v6.json')});
await fs.copyFile(path.join(work,'output/validated-handover-v6.pptx'),path.join(root,'sprint_E.29_increment_demo.pptx'));
console.log('Rendered and finalized',deck.slides.items.length,'handover slides');
