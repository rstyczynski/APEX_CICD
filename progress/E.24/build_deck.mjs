import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const skill=process.env.PRESENTATION_SKILL,root=process.cwd(),dir=path.join(root,'.local-apex/e24-deck');
const {Presentation,PresentationFile}=await import(pathToFileURL(path.join(process.env.E24_NODE_MODULES,'@oai/artifact-tool/dist/artifact_tool.mjs')).href).catch(async()=>await import(pathToFileURL(path.join(root,'.local-apex/e23-deck/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs')).href));
const {makeNativeBulletParagraphs,makeSpeakerNotesParagraphs,finalizePresentation}=await import(`${skill}/container_tools/artifact_tool_utils.mjs`);
const {defineLayoutSlot,fillLayoutSlot,addSlideNumber}=await import(`${skill}/container_tools/native_layout_slots.mjs`);
await fs.mkdir(dir+'/output',{recursive:true});
const specs=JSON.parse(await fs.readFile('progress/E.24/deck-spec.json','utf8'));
const p=Presentation.create({slideSize:{width:1280,height:720}}),master=p.masters.add('E24 body master');master.background.fill='#102638';
addSlideNumber(master,{position:{left:1190,top:675,width:45,height:25},style:{fontSize:'12pt',typeface:'Arial',color:'#CBDCEB',alignment:'right'}});
const layout=p.layouts.add('E24 body');layout.setParentLayoutId(master.id);
const title=defineLayoutSlot(layout,{name:'Title',type:'title',index:0,position:{left:60,top:42,width:1160,height:84},style:{fontSize:'30pt',typeface:'Arial',color:'#FFFFFF',autoFit:'none',insets:0}});
function tx(s,v,b,size='22pt',bullets=false,name='Body',font='Arial'){
 const sh=s.shapes.add({name,geometry:'textbox',position:b,fill:'none',line:{fill:'none',width:0}});sh.text=bullets?makeNativeBulletParagraphs(v.split('\n'),{marginLeftPoints:22.5,hangingPoints:13.5,spaceAfterPoints:13}):v;sh.text.style={fontSize:size,typeface:font,color:'#FFFFFF',autoFit:'none',insets:0};return sh;
}
for(let i=0;i<specs.length;i++){
 const a=specs[i],cover=a.kind==='cover',s=cover?p.slides.add():p.slides.add({layoutId:layout.id});s.background.fill='#102638';
 if(cover){tx(s,a.title,{left:60,top:150,width:1160,height:160},'42pt',false,'Title');tx(s,a.body,{left:60,top:360,width:1120,height:200},'25pt');}
 else {fillLayoutSlot(s,title,a.title);
 if(a.kind==='divider')tx(s,a.body,{left:60,top:230,width:1120,height:300},'29pt');
 else if(a.kind==='architecture'){
 const rows=[['Git and reviewer','Accepted application and migration source','Git history, PR review and candidate identity'],['SQLcl PROJECT 26.3.2','Committed source and project metadata','Export, stage, verify, release, package and deploy'],['APEXlang / APEX 26.2','Definitions, MMD and target context','Compile definitions, then execute application behavior'],['GitHub Actions / utPLSQL / browser','Reviewed candidate and explicit test inputs','Visible orchestration, API assertions and UI checks']];
 rows.forEach((v,j)=>{let y=150+j*120;tx(s,v[0],{left:60,top:y,width:380,height:80},'22pt');tx(s,v[1],{left:470,top:y,width:730,height:42},'20pt');tx(s,v[2],{left:470,top:y+48,width:730,height:65},'20pt');});
 }else if(a.image){
 for(const [suffix,position] of [['-notification.png',{left:780,top:130,width:440,height:110}],['-form.png',{left:60,top:240,width:1160,height:310}]]){const bytes=await fs.readFile('progress/E.24/screenshots/slides/'+a.image.replace('-slide.png',suffix));s.images.add({blob:bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),contentType:'image/png',alt:'Actual viewport crop: '+a.title,fit:'contain',position});}tx(s,a.body,{left:60,top:565,width:1160,height:100},'19pt');}

 else if(a.code){tx(s,a.body,{left:60,top:140,width:1160,height:175},'21pt');tx(s,a.code,{left:60,top:355,width:1160,height:250},'20pt',false,'Command','Courier');}
 else tx(s,a.body,{left:60,top:150,width:1160,height:500},a.kind==='agenda'?'25pt':'21pt',a.kind!=='agenda');
 }
 s.speakerNotes.text=makeSpeakerNotesParagraphs({cues:['Follow the E.24 walkthrough and identify the exact tested source. Distinguish native compiler checks, actual behavior, authenticated evidence and remaining production/E.25 limits.'],sources:['docs/apexlang-investigation.md','progress/E.24/sprint_E.24_tests.md','progress/E.24/sprint_E.24_bugs.md','progress/E.24/requirements-evidence.md','progress/E.24/sprint_E.24_increment_demo.md',...(a.image?['progress/E.24/screenshots/slides/'+a.image,'progress/E.24/screenshots/index.md']:[]),'BACKLOG.md PBI-097/098/101','PLAN.md Sprint E.24',...(a.sources||[])]});
 const png=await p.export({slide:s,format:'png',scale:1});await fs.writeFile(`${dir}/slide-${i+1}.png`,new Uint8Array(await png.arrayBuffer()));
}
await fs.writeFile('progress/E.24/tests/slide-map.json',JSON.stringify(specs.map((v,i)=>({slide:i+1,title:v.title})),null,2));
await(await PresentationFile.exportPptx(p)).save(dir+'/candidate.pptx');
const rev=process.env.DECK_REVISION||'1';
await finalizePresentation({workspaceDir:root,candidatePath:dir+'/candidate.pptx',finalPath:dir+`/output/validated-${rev}.pptx`,pythonExecutable:process.env.PRESENTATION_PYTHON,integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],fontPolicy:{basis:'user_request',families:['Arial','Courier'],requestQuote:"Use Courier for directory trees, command listings and code blocks in this project's PPTX decks; keep the deck's existing typography for explanatory prose."},verifyArtifactToolImport:true,receiptPath:root+`/progress/E.24/tests/deck-validation-${rev}.json`});
await fs.copyFile(dir+`/output/validated-${rev}.pptx`,'progress/E.24/sprint_E.24_increment_demo.pptx');console.log('Built and checked',specs.length,'slides');
