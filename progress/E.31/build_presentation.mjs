import fs from 'node:fs/promises';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {pathToFileURL} from 'node:url';
import {Presentation,PresentationFile} from '@oai/artifact-tool';
const repo=execFileSync('git',['rev-parse','--show-toplevel'],{encoding:'utf8'}).trim();
const root=path.join(repo,'progress/E.31');
const work=path.join(repo,'.local-apex/e31/presentation');
const skill=process.env.PRESENTATION_SKILL_DIR;
if(!skill)throw new Error('Set PRESENTATION_SKILL_DIR to the installed presentations skill directory');
const {defineLayoutSlot,fillLayoutSlot,addSlideNumber}=await import(pathToFileURL(path.join(skill,'container_tools/native_layout_slots.mjs')));
const {makeNativeBulletParagraphs,makeSpeakerNotesParagraphs,finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')));
const deck=Presentation.create({slideSize:{width:1280,height:720}});
const color={ink:'#142d4e',muted:'#455c75',light:'#f5f8fc'};
const family='Arial';
const master=deck.masters.add('E31 body');
addSlideNumber(master,{position:{left:1190,top:675,width:40,height:26},style:{typeface:family,fontSize:'11pt',color:color.muted}});
const layout=deck.layouts.add('E31 evidence');layout.setParentLayoutId(master.id);
const title=defineLayoutSlot(layout,{name:'Title',type:'title',index:0,position:{left:56,top:32,width:1170,height:62},style:{typeface:family,fontSize:'32pt',bold:true,color:color.ink}});
const sub=defineLayoutSlot(layout,{name:'Subtitle',type:'subtitle',index:1,position:{left:58,top:105,width:1164,height:56},style:{typeface:family,fontSize:'17pt',color:color.muted}});
const source=defineLayoutSlot(layout,{name:'Source',type:'body',index:2,position:{left:58,top:674,width:1100,height:28},style:{typeface:family,fontSize:'10pt',color:color.muted}});
function text(s,name,value,x,y,w,h,size=23,style={}){let t=s.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});t.text=value;t.text.style={typeface:family,fontSize:`${size}pt`,color:color.ink,insets:0,...style};return t;}
function notes(s,cues,sources=['progress/E.31/sprint_E.31_requirements_evidence.md']){s.speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources});}
function page(head,subtitle='',src='Source: E.31 native execution and requirement-to-evidence checklist'){let s=deck.slides.add({layoutId:layout.id});s.background.fill=color.light;fillLayoutSlot(s,title,head);fillLayoutSlot(s,sub,subtitle||' ');fillLayoutSlot(s,source,src);return s;}
function bullets(s,values,y=205,size=24){let t=text(s,'Body','',68,y,1140,Math.max(100,650-y),size);t.text=makeNativeBulletParagraphs(values,{marginLeftPoints:25,hangingPoints:13,spaceAfterPoints:19});t.text.style={typeface:family,fontSize:`${size}pt`,color:color.ink,insets:0};}
function code(s,value,y=205,h=370,size=21){text(s,'Command listing',value,68,y,1140,h,size,{typeface:'Courier'});}
function divider(head,value){let s=page(head);s.background.fill='#e4edf7';text(s,'Section emphasis',value,65,278,1120,180,35,{bold:true});notes(s,['Introduce the next part of the actual installer journey.']);}
let s=deck.slides.add();s.background.fill=color.ink;
text(s,'Cover title','Install or replace\na Foundation stack',68,150,1140,190,44,{bold:true,color:'#ffffff'});
text(s,'Cover subtitle','Sprint E.31 · handover review',72,390,1100,60,27,{color:'#c6deef'});
text(s,'Cover scope','Native Oracle, APEX and ORDS on Podman\nExplicit preservation and private cached defaults',72,495,1110,92,23,{color:'#ffffff'});
text(s,'Cover date','12 December 2026',72,625,1050,35,17,{color:'#c6deef',italic:true});notes(s,['Browser qualification and publication remain pending. The current evidence checklist defines actual completion.']);
s=page('Agenda','Follow one installation, preservation and cleanup journey');
text(s,'Agenda sequence','1. Goal and native responsibilities\n2. Select versions and initialize\n3. Keep a second stack and verify access\n4. Cleanup, failure and recovery\n5. Evidence, limits and next decisions',72,205,1130,400,27);notes(s,['The manual contains the complete project-authored SQL and explains each installer helper before invocation.']);
divider('Goal and native responsibilities','Replace disposable stacks or explicitly retain their data');
s=page('PBI-136 defines the accepted outcome','Initialization defaults to removing every owned stack in the selected lab');
bullets(s,['Select supported Oracle and APEX releases with compatible ORDS.','Remove selected stacks or all owned stack data.','Keep two independent usable stacks through explicit preservation.','Save generated passwords privately and update the cache after server changes.']);notes(s,['The requested version numbers are not fixed in PBI-136. The catalog is an implementation boundary and requires native qualification.'],['BACKLOG.md#pbi-136-install-selected-oracle-database-and-apex-versions-on-podman','PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman']);
s=page('Native tools perform the platform work','The adapter supplies selection, ownership checks and private input');
for(const [x,head,body] of [[65,'Podman','Containers, volumes\nnetworks and secrets'],[465,'Oracle and APEX','SQL*Plus and native\napexins.sql installation'],[865,'ORDS','Native installation\nand HTTP service']]){let box=s.shapes.add({name:head,geometry:'rect',position:{left:x,top:240,width:350,height:180},fill:'#e5edf5',line:{style:'solid',fill:'#7698b6',width:1}});box.text=head+'\n\n'+body;box.text.style={typeface:family,fontSize:'20pt',color:color.ink,insets:15,alignment:'center'};}
text(s,'Adapter explanation','Home state: 0600 password cache and narrow cleanup identity receipt\nSource: pinned images and checked Oracle archives',68,500,1140,120,23);notes(s,['No SQLcl PROJECT workflow or GitHub Actions sequencing is replaced. The private receipt supports ownership recovery only.']);
divider('Select versions and initialize','Inspect the lab before choosing destructive replacement');
s=page('Inspect existing native resources','Run from an APEX_CICD checkout in a private Bash terminal');
code(s,'cd "$(git rev-parse --show-toplevel)"\npython3 scripts/apex-lab.py list\ncode progress/E.31/',210,240,23);
text(s,'Expected inventory','Resource names and stack IDs precede READ_ONLY_INVENTORY.\nResolve ambiguous ownership before selecting removal.',70,510,1140,110,24);notes(s,['List inspects real resources. It does not run cleanup. A pending cleanup retains its identity record until removal and cache bookkeeping complete.']);
s=page('Default initialization discards owned stack data','The wrapper reuses the native installer and prepares E1_DEV_C and LAB_USER');
code(s,'bash docs/training/scripts/setup-apex-lab.sh --install \\\n  --database-version 23.26.3 --apex-version 24.2',205,230,22);
bullets(s,['Checks pins, ownership and ports before removing stacks.','Saves generated defaults before native installation.','Reports actual installed releases and private authentication results.'],455,22);notes(s,['The full project-authored SQL and account effects appear before this invocation in the manual. This is intentionally destructive in the selected lab.']);
s=page('The real stack passes native readback','Observed Oracle/APEX/ORDS execution on an isolated e31lab target');
code(s,'Database release: 23.26.3.0.0\nAPEX registry: 24.2.0 VALID\nORDS: 25.3.0.r2671248\nWorkspace: E1_DEV_C / LAB_USER ready\nPrivate cached account checks: passed\nStack: apex-cicd/e31lab/alpha ready',200,340,23);
text(s,'Evidence boundary','The SQL sentinel and unrelated workload marker also pass.\nFormal final-candidate gates remain separate.',70,565,1140,85,23);notes(s,['This slide is the first development execution, not a claim that final acceptance is complete.'],['progress/E.31/tests/dev-first-install.log']);
divider('Keep a second stack and verify access','Use a different name, independent volumes and free ports');
s=page('Preservation requires an explicit option','Native 26.1 / ORDS 26.1.1 installation and private verification passed');
code(s,'bash docs/training/scripts/setup-apex-lab.sh --install \\\n  --stack second --preserve-existing \\\n  --database-version 23.26.3 --apex-version 26.1 \\\n  --db-port 1522 --http-port 8081',205,300,21);
text(s,'Separate connections','First: //127.0.0.1:1521/FREEPDB1 and HTTP 8080\nSecond: //127.0.0.1:1522/FREEPDB1 and HTTP 8081',70,560,1140,95,23);notes(s,['The native tests use e31lab/beta and high ports 31522/38081. This user example selects second and default-lab ports. The evidence records the exact executed commands; browser inspection remains pending.']);
s=page('Verify privately before using the target','Cache updates follow a server-side password change');
code(s,'python3 scripts/apex-lab.py verify --stack second\npython3 scripts/apex-lab.py password --stack second \\\n  update ORACLE_PASSWORD',205,225,22);
bullets(s,['Hidden prompts update only the private cache.','Native verification checks actual passwords and release identity.','A removed stack retains historical defaults without claiming active service.'],450,22);notes(s,['Never expose the password get output in screenshots, logs or chat. The final live scenario changes SYSTEM, proves stale-cache failure, updates by private stdin and verifies recovery.']);
s=page('Application captures need a safe browser window','Browser automation host access is currently unavailable');
text(s,'Capture gap','No mock UI or generated screen is presented as execution evidence.\nThe gallery records the actual capture attempt and its cause.\nNative SQL, private authentication and HTTP checks remain separate.',70,235,1140,240,27);
text(s,'Requested recovery','Reconnect browser access or prepare an isolated application window.\nThen capture the start, significant actions and visible outcomes.',70,520,1140,110,23);notes(s,['Replace this limitation with real captures only after direct window/viewport inspection.'],['progress/E.31/screenshots/capture-gap.md','progress/E.31/screenshots/index.html']);
divider('Cleanup, failure and recovery','Preserve identity evidence when a native operation stops');
s=page('Selective and all-stack cleanup use native removal','The adapter validates the full selection before the first removal');
code(s,'bash scripts/apex-destroy.sh --stack second --dry-run\nbash scripts/apex-destroy.sh --stack second\nbash scripts/apex-destroy.sh --all',205,260,22);
bullets(s,['Selected cleanup keeps untargeted stacks and data.','All cleanup removes every owned selected-lab stack.','An unrelated consumer blocks removal before mutation.'],500,22);notes(s,['Each removed stack loses database data, ORDS configuration and APEX static files. Images, private defaults and host history remain. A pending receipt requires the complete original removal selection.']);
s=page('APEX 24.1 failed the actual native installation','The 23.26.3 database exposed a missing grant during APEX validation');
code(s,'ORA-20001: MISSING GRANT\nSYS.RESOLVE_SYNONYM to APEX_240100\nNative APEX registry result: INVALID\nAdapter result: nonzero, no ORDS/workspace setup',205,265,23);
text(s,'Consequence and next test','Beta became INVALID. Alpha and unrelated data remained intact.\nRecovery: selected beta cleanup and a native 26.1/26.1.1 retry.',70,535,1140,105,24);notes(s,['No APEX internal code or undocumented grant was changed. A different manager-selected native combination is being qualified against the unchanged PBI.'],['progress/E.31/tests/apex-24.1-compatibility-failure.md','progress/E.31/tests/dev-preserve-install.log']);
divider('Evidence, limits and next decisions','Acceptance follows native results and the completed audits');
s=page('Final acceptance checks every promised behavior','Unit checks do not replace the real Oracle and Podman sequence');
bullets(s,['Real separate connections, installed versions and retained SQL sentinels.','Selective cleanup and default replacement with targeted data absent.','Standalone all cleanup against two populated stacks.','Private password mismatch, cache update and authentication recovery.','Readable gallery, transcript, manual and inspected slides.'],195,23);notes(s,['The full requirement checklist distinguishes mandatory outcomes from implementation choices. No regression suite is run by explicit PLAN direction.']);
s=page('UI handover and publication remain pending','Native evidence and final delivery checks are recorded separately');
bullets(s,['Reviewed native installer, private account handling and passing unit checks.','Full native sequence: consult the timestamped final-candidate gate record.','Open: direct application captures, publication and final handover audit.','PBI-137, PBI-138 and PBI-139 remain outside this sprint.'],210,24);notes(s,['No closure is inferred from native checks alone. Browser rendering/navigation and affected-edition publication remain required.'],['progress/E.31/sprint_E.31_requirements_evidence.md','BACKLOG.md']);
s=page('Adjacent proposals retain their existing status','No follow-up PBI was registered or assigned by this sprint','Source: existing Product Owner backlog context captured for E.31');
bullets(s,['Repeatable CLI tool installation for Foundation lessons (PBI-137, Proposed).','Lesson readiness checks before native work (PBI-138, Proposed).','Learner-provided Oracle stack configuration (PBI-139, Proposed).'],210,24);notes(s,['These are pre-existing proposals outside E.31. Their verbatim definitions/statuses are captured in the linked scope context. PBI-136 remains the only assigned sprint item.'],['progress/E.31/backlog-scope-context.md']);
s=page('Q&A','Review the actual outputs and remaining decisions');
text(s,'Closing discussion','Inspect the requirement checklist, native logs and gallery.\nConfirm the supported version catalog and operating limits.\nResume any open acceptance check before sprint closure.',70,245,1140,240,30);notes(s,['Record actual review feedback and limits without inventing Product Owner satisfaction.']);
await fs.mkdir(path.join(work,'renders'),{recursive:true});
for(const [i,slide] of deck.slides.items.entries()){
 let png=await deck.export({slide,format:'png',scale:1});
 await fs.writeFile(path.join(work,'renders',`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));
}
const candidate=path.join(work,'build/candidate.pptx');await(await PresentationFile.exportPptx(deck)).save(candidate);
const buildStamp=Date.now();
const final=path.join(work,'output',`e31-${buildStamp}.pptx`);
const receipt=path.join(work,`validation-${buildStamp}.json`);
await finalizePresentation({workspaceDir:work,candidatePath:candidate,finalPath:final,pythonExecutable:process.env.RUNTIME_PYTHON||'python3',integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],fontPolicy:{basis:'user_request',families:['Arial','Courier'],requestQuote:"Use Courier for directory trees, command listings and code blocks in this project's PPTX decks; keep the deck's existing typography for explanatory prose."},verifyArtifactToolImport:true,requiredNativeTableOwnerSlides:[],requiredNativeChartOwnerSlides:[],receiptPath:receipt});
await fs.copyFile(final,path.join(root,'sprint_E.31_increment_demo.pptx'));
await fs.copyFile(receipt,path.join(root,'tests/presentation-validation.json'));
console.log('Exported handover review material with '+deck.slides.items.length+' slides');
