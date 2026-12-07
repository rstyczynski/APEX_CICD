import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {Presentation, PresentationFile} from '@oai/artifact-tool';

const root=path.resolve('progress/E.27.1');
const work=path.resolve('.local-apex/e27-1/presentation');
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
function page(head,subtitle='',src='Source: E.27.1 actual execution and acceptance checklist'){let s=deck.slides.add({layoutId:layout.id});s.background.fill=color.light;fillLayoutSlot(s,title,head);fillLayoutSlot(s,sub,subtitle||' ');fillLayoutSlot(s,source,src);return s;}
function notes(s,cues,sources=['progress/E.27.1/requirements-evidence.md','progress/E.27.1/user_manual.md']){s.speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources});}
function bullets(s,values,x=68,y=206,w=1136,h=380,size=24){let t=text(s,'Body', '',x,y,w,h,size);t.text=makeNativeBulletParagraphs(values,{marginLeftPoints:25,hangingPoints:13,spaceAfterPoints:19});t.text.style={typeface:family,fontSize:`${size}pt`,color:color.ink,insets:0};return t;}
function divider(head,caption){let s=page(head,' ');s.background.fill='#e4edf7';text(s,'Section emphasis',caption,65,278,1120,180,35,{bold:true});notes(s,['Introduce this section before changing repository roles.']);return s;}
async function shot(s,file,pos,crop){const bytes=await fs.readFile(path.join(root,'screenshots',file));s.images.add({blob:bytes,contentType:'image/png',alt:file,fit:'contain',position:pos,...(crop?{crop}:{} )});let f=s.placeholders.items.find(p=>p.name==='Source');if(f)f.text='Evidence: capture '+Number.parseInt(file,10)+' in the E.27.1 screenshot gallery and its linked execution record';}

let s=deck.slides.add();s.background.fill=color.ink;
text(s,'Cover title','Foundation transfers\nin VS Code',68,150,1110,184,48,{color:color.white,bold:true});
text(s,'Cover subtitle','Sprint E.27.1 · Graphical companion to E.27',72,388,1110,60,24,{color:'#c6deef'});
text(s,'Cover draft state','Both directions replayed in the actual editor',72,488,1110,60,23,{color:'#f9ce92'});
text(s,'Cover date','7 December 2026',72,584,900,40,17,{color:'#c6deef',italic:true});
notes(s,['Show how a developer selects partner changes in the real editor. State the pending reverse replay before presenting evidence.']);

s=page('Agenda','Follow the same SQL story and commit selections as E.27');
text(s,'Numbered agenda','1. Scope and native tools\n2. The single forward fix\n3. The dependent reverse selection\n4. Verification limits and next actions',75,215,1120,330,28);
notes(s,['The sequence follows the manual. Open the corresponding live VS Code views when the UI connection is available.']);
divider('Scope and native tools','One SQL fix forward, three related commits back');
s=page('Git owns the recorded changes','VS Code and Git Graph expose the operations through graphical controls');
for(const [x,head,body] of [[65,'Developer','Edits SQL and selects commits\nSynthetic training files'],[475,'VS Code + Git Graph','Shows diffs and source history\nRecord Origin enabled'],[885,'Git repositories','Stores commits and tags\nFetches partner history']]){
let q=s.shapes.add({name:head,geometry:'rect',position:{left:x,top:225,width:330,height:210},fill:'#e1eaf5',line:{style:'solid',fill:'#bfccdd',width:1}});
text(s,head+' heading',head,x+18,245,294,53,22,{bold:true});text(s,head+' responsibility',body,x+18,314,294,100,18);
}
text(s,'Historical SQL qualification','E.27 owns the historical Oracle results. E.27.1 runs no test or regression gates.',70,494,1140,100,23);
notes(s,['Explain that fetching makes history available without applying changes. No custom Git or pipeline implementation is introduced.']);
divider('The single forward fix','Send from 1.x and receive on 2.x main');
s=page('Start at the recorded release tags','Fresh local main starts at v1.1.0 in 1.x and v2.0.0 in 2.x');
text(s,'Baseline one','1.x source\nv1.1.0\nOriginal formatter',70,210,470,180,28,{bold:true});
text(s,'Baseline two','2.x receiver\nv2.0.0\nOriginal formatter',690,210,470,180,28,{bold:true});
text(s,'Baseline operations','Git: Clone  ·  Git: Checkout to...  ·  recreate local main at the tag',70,460,1130,70,21);
text(s,'Baseline privacy','Use the isolated training profile. Close Welcome and inspect the window before capture.',70,560,1130,65,19);
notes(s,['Show each tag in the checkout picker, then show clean local main. Do not select the newer origin/main history.'],['progress/E.27.1/screenshots/02-select-1x-baseline-tag.png','progress/E.27.1/screenshots/08-select-2x-baseline-tag.png','progress/E.27.1/user_manual.md#1-prepare-an-isolated-window-and-fresh-clones']);
s=page('Edit, inspect and commit the whitespace fix','1.x Source Control shows the actual saved SQL change');
await shot(s,'04-whitespace-fix-diff.png',{left:56,top:185,width:1168,height:300},{left:0,top:0,right:0,bottom:.59});
text(s,'Exact changed return',"return 'Hello '||trim(p_name);",70,505,1138,65,25,{typeface:'Courier'});
text(s,'Forward commit controls','Stage format_message.sql → Commit “Fix greeting whitespace” → tag e27-whitespace-fix',70,585,1138,60,17);
notes(s,['The edit changes source only and does not execute Oracle. The capture records the working-tree diff before staging.'],['progress/E.27.1/screenshots/04-whitespace-fix-diff.png','progress/E.27.1/user_manual.md#2-make-and-receive-the-one-whitespace-fix']);
s=page('Fetch the local sending clone as partner','The fetched fix appears while receiving main stays at v2.0.0');
await shot(s,'10-forward-partner-fetched-main-unchanged.png',{left:52,top:180,width:1176,height:425},{left:.04,top:.10,right:.39,bottom:.52});
text(s,'Fetch interpretation','partner/main is available to inspect. Fetch has not applied the formatter change.',68,613,1140,46,18);
notes(s,['Use Git Graph Repository Settings, Add Remote, partner, the fresh 1.x folder, and Fetch Immediately. Close the settings panel before comparing commits.'],['progress/E.27.1/screenshots/09-add-forward-partner-remote.png','progress/E.27.1/screenshots/10-forward-partner-fetched-main-unchanged.png']);
s=page('Compare the formatter before receiving it','Receiver on the left, sending fix on the right in this actual comparison');
await shot(s,'11-forward-before-source-target-comparison.png',{left:56,top:180,width:1168,height:380},{left:0,top:0,right:0,bottom:.60});
text(s,'Comparison meaning','The source adds trim(p_name). Line-specific APIs remain outside this selected fix.',68,588,1140,65,22);
notes(s,['Read the revision labels in the actual diff. The comparison order differs from the E.27 code --diff display, while the selected SQL change is the same.'],['progress/E.27.1/screenshots/11-forward-before-source-target-comparison.png']);
s=page('Select only the tagged whitespace commit','Right-click the source commit → Cherry Pick... → Record Origin');
await shot(s,'12-forward-cherry-pick-record-origin.png',{left:55,top:178,width:1170,height:430},{left:.25,top:.36,right:.24,bottom:.38});
text(s,'No commit setting','Leave No Commit unchecked and confirm Yes, cherry pick.',70,615,1130,40,20);
notes(s,['The dialog names exactly one source commit. Record Origin supplies the native Git -x trailer required by E.27.'],['progress/E.27.1/screenshots/12-forward-cherry-pick-record-origin.png']);
s=page('Inspect the new receiving commit','The baseline parent and source trailer establish the one-commit transfer');
await shot(s,'13-forward-receiver-origin-attribution.png',{left:56,top:175,width:1168,height:440},{left:.02,top:.16,right:.42,bottom:.49});
text(s,'Forward count','Observed: exactly one commit above v2.0.0. The source and receiving formatter bytes match.',68,618,1140,42,19);
notes(s,['Open the receiving commit details, then compare the source and receiver again. format_message.sql disappears from the differences.'],['progress/E.27.1/screenshots/13-forward-receiver-origin-attribution.png','progress/E.27.1/screenshots/14-forward-after-comparison-formatter-absent.png','progress/E.27.1/tests/forward-observation.log']);
divider('The dependent reverse selection','Receive the prerequisites in order and leave diagnostics behind');
s=page('Preserve the accepted reverse sequence','Actual ordered selection from the four source commits');
text(s,'Reverse ordered selection','1. e27-define-limit\n2. e27-use-limit\n3. e27-install-limit',72,208,1100,215,27,{typeface:'Courier'});
text(s,'Unrelated source commit','Leave e27-diagnostics-only on 2.x. It sits between prerequisite and use in source history.',72,453,1100,96,23);
text(s,'Reverse expected result','Observed: three receiving commits, matching selected SQL, preserved 1.x API.',72,582,1100,62,20);
notes(s,['Show the four tagged source commits. Diagnostics sits between define-limit and use-limit, which requires an explicit selection.'],['progress/E.27/sprint_E.27_user_manual.md#3-receive-the-related-changes-in-1x','progress/E.27.1/user_manual.md#3-create-and-select-the-reverse-changes']);
s=page('Inspect four source commits before selecting three','Diagnostics is independent of the greeting-length installation');
await shot(s,'23-reverse-four-source-tags.png',{left:56,top:178,width:1168,height:390},{left:.04,top:.13,right:.12,bottom:.59});
text(s,'Source sequence','Define limit, diagnostics, use limit, installer ordering. Select only the related tags.',68,595,1140,56,20);
notes(s,['Inspect each source diff. The receiving API remains 1.x-specific.'],['progress/E.27.1/screenshots/23-reverse-four-source-tags.png','progress/E.27.1/screenshots/29-reverse-before-unobstructed-comparison.png']);
s=page('Receive the prerequisite before its dependents','The first confirmation selects e27-define-limit with Record Origin');
await shot(s,'33-reverse-pick-1-define-limit.png',{left:56,top:178,width:1168,height:425},{left:.25,top:.36,right:.24,bottom:.38});
text(s,'Following selections','Repeat for e27-use-limit and e27-install-limit. Never select e27-diagnostics-only.',68,611,1140,45,19);
notes(s,['Perform three individual cherry-picks, checking each source ID and origin setting.'],['progress/E.27.1/screenshots/33-reverse-pick-1-define-limit.png','progress/E.27.1/screenshots/34-reverse-pick-2-use-limit.png','progress/E.27.1/screenshots/35-reverse-pick-3-installer-order.png']);
s=page('Compare the final receiving and sending snapshots','Selected SQL no longer appears in the differences');
await shot(s,'40-reverse-final-source-receiver-comparison.png',{left:660,top:178,width:565,height:420},{left:.53,top:.18,right:.01,bottom:.39});
text(s,'Matching selected files','Selected SQL matches',68,210,550,60,25,{bold:true});
text(s,'Matching file names','greeting_limit.sql\nformat_message.sql\ninstall.sql',68,306,550,150,22,{typeface:'Courier'});
text(s,'Remaining differences','diagnostics.sql stays source-only. The line-specific API and contract remain distinct.',68,612,1140,45,19);
notes(s,['The read-only Git receipt independently checks exact selected bytes, three ordered source trailers and both preserved baseline APIs.'],['progress/E.27.1/screenshots/40-reverse-final-source-receiver-comparison.png','progress/E.27.1/screenshots/41-diagnostics-excluded-from-receiver.png','progress/E.27.1/tests/final-git-observation.log']);
s=page('Recover an editor focus error before committing','The disposable SQL folder was renamed accidentally, then restored through Explorer');
await shot(s,'19-training-folder-restored.png',{left:56,top:178,width:1168,height:340},{left:0,top:0,right:0,bottom:.52});
text(s,'Recovery result','Detected before staging. Restore the folder name, create diagnostics through New File, then inspect the diff.',68,550,1140,92,21);
notes(s,['The initial UI-tool interruption recovered. A later misfocused paste affected an unsaved formatter buffer; canceling the commit and restoring the exact SQL prevented that text from entering history. Final working trees are clean and selected files match.'],['progress/E.27.1/screenshots/18-detected-training-folder-rename.png','progress/E.27.1/screenshots/19-training-folder-restored.png','progress/E.27.1/sprint_E.27.1_implementation.md']);
divider('Verification limits and next actions','Inspect the result, retained evidence and remaining boundaries');
s=page('Both graphical transfer outcomes are verified','The evidence covers native Git selection and source preservation');
bullets(s,['The forward one-commit transfer has actual graphical and Git evidence.','The reverse selection received exactly three attributed commits and excluded diagnostics.','The offline gallery and chat archive state their coverage and limitations.','Historical E.27 Oracle results retain their original scope. No fresh database qualification is claimed.'],68,194,1144,420,22);
notes(s,['Distinguish current graphical/Git proof from historical Oracle results. Earlier raw accessibility output exposed unrelated metadata; the versioned archive redacts it and records the limitation.'],['progress/E.27.1/requirements-evidence.md','progress/E.27.1/sprint_E.27.1_handover.md','progress/E.27.1/chat/index.md']);
s=page('Questions and next steps','Inspect the selected changes, exclusions and evidence before accepting the handover');
text(s,'Closing question','Which selected changes should 1.x receive,\nand why does diagnostics stay on 2.x?',70,242,1130,180,34,{bold:true});
text(s,'Closing limit','One fix forward. Three dependent changes back. Diagnostics stays on 2.x.',70,544,1130,80,22,{color:color.amber});
notes(s,['Invite inspection of the actual result and record the Product Owner’s actual feedback.']);

for(let i=0;i<deck.slides.items.length;i++){
 const png=await deck.export({slide:deck.slides.items[i],format:'png',scale:1});
 await fs.writeFile(path.join(work,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));
}
const candidate=path.join(work,'candidate.pptx');await (await PresentationFile.exportPptx(deck)).save(candidate);
await fs.writeFile(path.join(work,'deck-model.json'),JSON.stringify({slideCount:deck.slides.items.length,typeface:family,stage:'graphical replay verified; lifecycle/privacy decision separately recorded'},null,2));
if(process.env.FINALIZE_PRESENTATION==='1'){
 const result=await finalizePresentation({workspaceDir:path.resolve('.'),candidatePath:candidate,finalPath:path.join(work,'validated-'+(process.env.PRESENTATION_REVISION||'draft')+'.pptx'),pythonExecutable:process.env.RUNTIME_PYTHON,integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],fontPolicy:{basis:'user_request',families:[family,'Courier'],requestQuote:'Use Courier for directory trees, command listings and code blocks in this project’s PPTX decks.'},verifyArtifactToolImport:true,receiptPath:path.join(root,'tests/deck-validation-'+(process.env.PRESENTATION_REVISION||'draft')+'.json')});
 console.log('Validated presentation draft:',result.finalPath||'see receipt');
 await fs.copyFile(path.join(work,'validated-'+(process.env.PRESENTATION_REVISION||'draft')+'.pptx'),path.join(root,'sprint_E.27.1_increment_demo.pptx'));
}
console.log(`Rendered ${deck.slides.items.length} slides. See handover for lifecycle status.`);
