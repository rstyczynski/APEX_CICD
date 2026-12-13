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
text(s,'Cover scope','Native Oracle, APEX and ORDS on Podman\nExplicit replacement and private cached defaults',72,495,1110,92,23,{color:'#ffffff'});
text(s,'Cover date','13 December 2026',72,625,1050,35,17,{color:'#c6deef',italic:true});notes(s,['Both actual APEX administration logins are verified. Consult the current checklist for publication and closure state.']);
s=page('Agenda','Follow installation, existing-stack reporting and explicit replacement');
text(s,'Agenda sequence','1. Goal and native responsibilities\n2. Select versions and initialize\n3. Keep a second stack and verify access\n4. Cleanup, failure and recovery\n5. Evidence, limits and next decisions',72,205,1130,400,27);notes(s,['The manual contains the complete project-authored SQL and explains each installer helper before invocation.']);
divider('Goal and native responsibilities','Replace disposable stacks or explicitly retain their data');
s=page('The PO revised existing-stack behavior','13 December 2026: reporting is the default; replacement is explicit');
bullets(s,['Select supported Oracle and APEX releases with compatible ORDS.','Remove selected stacks or all owned stack data.','Keep other stacks automatically; replace only the selected stack with --replace.','Save generated passwords privately and update the cache after server changes.']);notes(s,['The latest PO request supersedes the earlier implicit all-stack replacement contract. Historical PBI-136 qualification remains tied to source03960549. The current source and updated fixtures are not executed or tested at the PO request.'],['BACKLOG.md#pbi-136-install-selected-oracle-database-and-apex-versions-on-podman','PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman']);
s=page('Native tools perform the platform work','The adapter supplies selection, ownership checks and private input');
for(const [x,head,body] of [[65,'Podman','Containers, volumes\nnetworks and secrets'],[465,'Oracle and APEX','SQL*Plus and native\napexins.sql installation'],[865,'ORDS','Native installation\nand HTTP service']]){let box=s.shapes.add({name:head,geometry:'rect',position:{left:x,top:240,width:350,height:180},fill:'#e5edf5',line:{style:'solid',fill:'#7698b6',width:1}});box.text=head+'\n\n'+body;box.text.style={typeface:family,fontSize:'20pt',color:color.ink,insets:15,alignment:'center'};}
text(s,'Adapter explanation','Home state: 0600 password cache and narrow cleanup identity receipt\nSource: pinned images and checked Oracle archives',68,500,1140,120,23);notes(s,['No SQLcl PROJECT workflow or GitHub Actions sequencing is replaced. The private receipt supports ownership recovery only.']);
divider('Select versions and initialize','Inspect the lab before choosing destructive replacement');
s=page('Create or start the apex-cicd Podman VM','macOS: containers and persistent volumes live inside the selected VM','Source: user manual, Create or start the apex-cicd Podman VM');
text(s,'Creation scope','Only when the machine is absent:',68,182,1140,45,22);
code(s,'podman machine init --cpus 4 --memory 12288 \\\n  --disk-size 50 --now --update-connection=false apex-cicd',238,125,21);
text(s,'Startup scope','If it exists but is stopped, start it; skip if already running:',68,412,1140,45,22);
code(s,'podman machine start --update-connection=false apex-cicd',478,85,21);
text(s,'Read before changing','Inspect first: podman machine list\nCreation/startup does not install Oracle, APEX or ORDS',68,580,1140,72,21);
notes(s,['Inspect the native machine list first. Never recreate an existing machine just to change capacity. The shown 4CPU/12GiB/50GiB allocation is the prior two-stack qualification environment, not guaranteed free resources. The initializer also supports smaller automatic bootstrap; the manual distinguishes that path.']);
s=page('Inspect existing native resources','Run from an APEX_CICD checkout in a private Bash terminal');
code(s,'cd "$(git rev-parse --show-toplevel)"\npython3 scripts/apex-lab.py list\ncode progress/E.31/',210,240,23);
text(s,'Expected inventory','Resource names and stack IDs precede READ_ONLY_INVENTORY.\nResolve ambiguous ownership before selecting removal.',70,510,1140,110,24);notes(s,['List inspects real resources. It does not run cleanup. A pending cleanup retains its identity record until removal and cache bookkeeping complete.']);
s=page('Existing stacks are reported without reinstalling','An absent selected stack is installed; an existing stack needs --replace');
code(s,'bash docs/training/scripts/setup-apex-lab.sh --install \\\n  --database-version 23.26.3 --apex-version 24.2',205,230,22);
bullets(s,['Existing resources: report native properties and cached access hints.','Absent target: check capacity, pins, ownership and ports, then install.','To discard selected data and reinstall, add --replace.'],455,22);notes(s,['The full project-authored SQL and account effects appear before this invocation in the manual. Without --replace, any surviving selected native resource produces STACK_EXISTS and replacement guidance. This informative path does not install or delete stack resources; cached properties are not readiness evidence.']);
s=page('The real stack passes native readback','Observed Oracle/APEX/ORDS execution on an isolated e31lab target');
code(s,'Database release: 23.26.3.0.0\nAPEX registry: 24.2.0 VALID\nORDS: 25.3.0.r2671248\nWorkspace: E1_DEV_C / LAB_USER ready\nPrivate cached account checks: passed\nStack: apex-cicd/e31lab/alpha ready',200,340,23);
text(s,'Evidence boundary','The SQL sentinel and unrelated workload marker also pass.\nFormal final-candidate gates remain separate.',70,565,1140,85,23);notes(s,['This slide is the first development execution, not a claim that final acceptance is complete.'],['progress/E.31/tests/dev-first-install.log']);
divider('Keep a second stack and verify access','Use a different name, independent volumes and free ports');
s=page('A new stack retains existing stacks automatically','Choose a different unused name and free ports; no preservation flag');
code(s,'bash docs/training/scripts/setup-apex-lab.sh --install \\\n  --stack second \\\n  --database-version 23.26.3 --apex-version 26.1 \\\n  --db-port 1522 --http-port 8081',205,300,21);
text(s,'Separate connections','First: //127.0.0.1:1521/FREEPDB1 and HTTP 8080\nSecond: //127.0.0.1:1522/FREEPDB1 and HTTP 8081',70,560,1140,95,23);notes(s,['The native tests use e31lab/beta and high ports 31522/38081. This user example selects second and default-lab ports. The evidence records the exact executed commands; both browser administrator sign-ins also passed.']);
s=page('Use --replace to recreate only the selected stack','Existing resources are reported unchanged until replacement is explicit','Source: user manual, Overwrite one named stack while keeping the others');
text(s,'Preserve or replace','No --replace: report an existing stack; create an absent stack\n--replace: discard and recreate only the selected stack\nOther stacks remain; all-stack cleanup is a separate explicit action',68,190,1140,160,23);
code(s,'bash docs/training/scripts/setup-apex-lab.sh --install \\\n  --replace --stack another \\\n  --database-version 23.26.3 --apex-version 24.2 \\\n  --db-port 1523 --http-port 8082',405,225,21);
notes(s,['This is a destructive selected replacement example. It removes another containers, persistent volumes and secret, preserving other stacks. The former --preserve-existing and --overwrite flags are removed and rejected. --replace remains subject to ownership/consumer/identity checks. A partial existing stack is reported first unless --replace is explicit.']);
s=page('Verify privately before using the target','Cache updates follow a server-side password change');
code(s,'python3 scripts/apex-lab.py verify --stack second\npython3 scripts/apex-lab.py password --stack second \\\n  update ORACLE_PASSWORD',205,225,22);
bullets(s,['Hidden prompts update only the private cache.','Native verification checks actual passwords and release identity.','A removed stack retains historical defaults without claiming active service.'],450,22);notes(s,['Never expose the password get output in screenshots, logs or chat. The final live scenario changes SYSTEM, proves stale-cache failure, updates by private stdin and verifies recovery.']);
s=page('Use HTTP for APEX and Oracle Net for the database','The another example publishes HTTP 8082 and database port 1523','Source: scripts/apex-lab.py, connection_summary; user manual');
text(s,'Browser label','Browser / HTTP',68,200,1140,45,24,{bold:true});
code(s,'http://127.0.0.1:8082/ords/',258,70,29);
text(s,'Database label','Database connection for SQLcl or SQL*Plus',68,365,1140,50,24,{bold:true});
code(s,'//127.0.0.1:1523/FREEPDB1',432,70,29);
text(s,'Protocol explanation','curl to database port 1523 can return “Empty reply from server”.\nUse the HTTP URL for a browser and the Oracle Net address for SQL.',68,565,1140,86,23);
notes(s,['After successful verification INSTANCE_SUMMARY labels both addresses using the selected instance ports. Existing-stack reporting also prints it when cached credentials are available, explicitly marked as unverified hints. A TCP listener accepting a connection is not HTTP readiness or a successful Oracle login. The revised output is source-inspected only; no installer tests were run.']);
s=page('Find passwords for the selected instance','Locations and retrieval commands are printed; password values are omitted','Source: scripts/apex-lab.py, connection_summary and PASSWORDS_SAVED');
code(s,'~/.config/apex-cicd/passwords.json\nstacks[\'apex-cicd/foundation/another\'].passwords',190,115,22);
text(s,'Account mapping','ADMIN / INTERNAL: APEX_ADMIN_PASSWORD\nLAB_USER / E1_DEV_C: LAB_USER\nDatabase SYSTEM: ORACLE_PASSWORD; SYS: SYS_PASSWORD',68,335,1140,145,22);
code(s,'python3 scripts/apex-lab.py password --connection apex-cicd \\\n  --lab foundation --stack another get APEX_ADMIN_PASSWORD',500,115,20);
notes(s,['The actual resolved cache path is printed, including a custom --cache. Existing-stack reports label cached versions/endpoints as unverified and identify missing cache records. The generated retrieval commands include all four selectors: connection, lab, stack and cache. Use a private interactive terminal at the checkout root and never record or redirect the secret result. REST/pool account commands are also listed; LAB_USER is omitted if not provisioned. PASSWORDS_SAVED prints location before native installation so partial failures remain diagnosable.']);
for(const [slug,head,subhead,caption] of [
 ['containers','Podman Desktop shows both containers running','User-provided observation; the screenshot labels the environment podman','Database: apex-another-db, port 1523. ORDS: apex-another-ords, port 8082.'],
 ['volumes','Persistent volumes are separate from containers','User-provided observation; deleting a container can leave its data volume','apex-another-data, apex-another-images and apex-another-ords-config are present.'],
 ['networks','Inspect stack networks in Podman Desktop','User-provided observation; use explicit CLI connection to confirm the VM','apex-another-net and bridge are present. The bridge row is not a cleanup selection.']
]){
 s=page(head,subhead,'Evidence: screenshots/podman-desktop-'+slug+'.png; tests/podman-desktop-user-observation.html#'+slug);
 const b=await fs.readFile(path.join(root,'screenshots/podman-desktop-'+slug+'.png'));
 s.images.add({blob:b,contentType:'image/png',alt:head,fit:'contain',position:{left:55,top:190,width:1170,height:365}});
 text(s,'Observed result',caption,65,579,1150,80,20);
 notes(s,['Actual user-supplied Podman Desktop image received 13 December 2026 after the Product Owner reported success. Capture time and precise executed revision were not supplied. Pixel crop only; original and crop coordinates/hashes retained. These images do not establish SQL login, APEX sign-in, capacity or every recovery branch. Select the intended engine in Desktop; its podman environment label alone does not establish the apex-cicd VM.'],['progress/E.31/tests/podman-desktop-user-observation.html','progress/E.31/screenshots/podman-desktop-provenance.json']);
}
s=page('Both independent APEX targets accept ADMIN sign-in','Actual beta Administration Services · APEX 26.1.0 · port 38081','Evidence: screenshots/beta-administration-authenticated.png · tests/browser-interactions.html#beta-authenticated');
{const b=await fs.readFile(path.join(root,'screenshots/beta-administration-authenticated.png'));s.images.add({blob:b,contentType:'image/png',alt:'Actual beta authenticated Administration Services, Oracle APEX 26.1.0',fit:'contain',position:{left:145,top:172,width:990,height:475}});}
notes(s,['Actual native Chrome viewport, no credentials or address bar. Alpha separately accepted ADMIN on port 38080 with APEX 24.2.0. The gallery preserves both starting forms and authenticated outcomes. These fresh handover targets were created after the formal cleanup replay.'],['progress/E.31/screenshots/index.html','progress/E.31/tests/browser-interactions.html']);
divider('Cleanup, failure and recovery','Preserve identity evidence when a native operation stops');
s=page('Choose selective removal or all-stack removal','Separate destructive alternatives; inspect each plan before deleting');
text(s,'Selected scope','Remove only second in foundation:',68,185,1140,45,23);
code(s,'bash scripts/apex-destroy.sh --stack second --dry-run',240,70,21);
code(s,'bash scripts/apex-destroy.sh --stack second',325,70,21);
text(s,'All scope warning','Separate alternative: discard EVERY foundation stack and its data:',68,435,1140,65,23,{bold:true});
code(s,'bash scripts/apex-destroy.sh --lab foundation --all',530,70,21);
notes(s,['These are separate choices, never one combined copyable sequence. The first dry run and selected removal retain default; all is destructive to every owned foundation stack. To clean the retained sprint handover targets use the handover’s exact e31lab/cache commands, not foundation.'],['progress/E.31/sprint_E.31_user_manual.md','progress/E.31/sprint_E.31_handover.md']);
s=page('Cleanup reports deleted and already absent objects','Partially deleted stacks retain native identity and ownership checks','Source: BUG-197/198 corrections; user manual, Partial external deletion');
code(s,'ALREADY ABSENT container apex-ords (...)\nREMOVE container apex-db\nFORCE REMOVE container apex-db (...)\nDELETED container apex-db\nCLEANUP_RESULT deleted=... already_absent=... retained=...',200,260,22);
text(s,'Recovery boundary','Illustrative output, not an execution receipt. A native stop/removal failure\nuses guarded native force removal for the same selected container ID.\nForeign identities and unrelated data consumers remain protected.',68,520,1140,125,22);
notes(s,['A missing network prevented graceful native removal in the user-reported run. The PO-authorized one-off native force removal succeeded; the scripted fallback itself was not tested. No global pruning, VM reset or force removal of volumes is introduced. Capacity admission occurs before cleanup, repeats after downloads and rechecks memory before ORDS.']);
s=page('APEX 24.1 failed the actual native installation','The 23.26.3 database exposed a missing grant during APEX validation');
code(s,'ORA-20001: MISSING GRANT\nSYS.RESOLVE_SYNONYM to APEX_240100\nNative APEX registry result: INVALID\nAdapter result: nonzero, no ORDS/workspace setup',205,265,23);
text(s,'Recorded consequence and recovery','Beta became INVALID. Alpha and unrelated data remained intact.\nRecovery: selected beta cleanup and a native 26.1/26.1.1 retry.',70,535,1140,105,24);notes(s,['No APEX internal code or undocumented grant was changed. The later APEX 26.1 / ORDS 26.1.1 combination passed the original native qualification against the unchanged PBI.'],['progress/E.31/tests/apex-24.1-compatibility-failure.md','progress/E.31/tests/dev-preserve-install.log']);
divider('Evidence, limits and next decisions','Acceptance follows native results and the completed audits');
s=page('Keep original proof separate from the revised contract','Unit checks do not replace the real Oracle and Podman sequence');
bullets(s,['Real separate connections, installed versions and retained SQL sentinels.','Current unrun contract: existing report, absent create, selected --replace.','Standalone all cleanup against two populated stacks.','Private password mismatch, cache update and authentication recovery.','Readable gallery, transcript, manual and inspected slides.'],195,23);notes(s,['The full requirement checklist distinguishes mandatory outcomes from implementation choices. No regression suite is run by explicit PLAN direction.']);
s=page('Native acceptance and browser sign-in are verified','Original qualification is revision-specific; later fixes remain untested');
bullets(s,['Original source03960549: native A2 3/3 and A3 2/2 passed.','New --replace/report behavior: source-inspected; no tests by PO request.','Original browser sign-ins verified; later Desktop images are user observations.','PBI-137, PBI-138 and PBI-139 remain outside this sprint.'],210,24);notes(s,['Original sprint closure is recorded. Do not extend its qualification to changed source or infer every acceptance outcome from user-provided screenshots.'],['progress/E.31/sprint_E.31_requirements_evidence.md','BACKLOG.md']);
s=page('Adjacent proposals retain their existing status','No follow-up PBI was registered or assigned by this sprint','Source: existing Product Owner backlog context captured for E.31');
bullets(s,['Repeatable CLI tool installation for Foundation lessons (PBI-137, Proposed).','Lesson readiness checks before native work (PBI-138, Proposed).','Learner-provided Oracle stack configuration (PBI-139, Proposed).'],210,24);notes(s,['These are pre-existing proposals outside E.31. Their verbatim definitions/statuses are captured in the linked scope context. PBI-136 remains the only assigned sprint item.'],['progress/E.31/backlog-scope-context.md']);
s=page('Q&A','Review the actual outputs and remaining decisions');
text(s,'Closing discussion','Inspect the requirement checklist, native logs and gallery.\nConfirm the supported version catalog and operating limits.\nUse each instance’s labeled endpoint and private password record.',70,245,1140,240,30);notes(s,['Record actual review feedback and limits without inventing Product Owner satisfaction.']);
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
