import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const root=process.cwd(),skill=process.env.PRESENTATION_SKILL,dir=path.join(root,'.local-apex/e26-deck');
const {Presentation,PresentationFile}=await import(pathToFileURL(path.join(root,'.local-apex/e23-deck/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs')).href);
const {makeNativeBulletParagraphs,makeSpeakerNotesParagraphs,finalizePresentation}=await import(`${skill}/container_tools/artifact_tool_utils.mjs`);
const {defineLayoutSlot,fillLayoutSlot,addSlideNumber}=await import(`${skill}/container_tools/native_layout_slots.mjs`);
await fs.mkdir(dir+'/output',{recursive:true});
const specs=JSON.parse(await fs.readFile('progress/E.26/deck-spec.json','utf8'));
const p=Presentation.create({slideSize:{width:1280,height:720}}),master=p.masters.add('E26 body master');master.background.fill='#102638';
addSlideNumber(master,{position:{left:1190,top:675,width:45,height:25},style:{fontSize:'12pt',typeface:'Arial',color:'#CBDCEB',alignment:'right'}});
const layout=p.layouts.add('E26 body');layout.setParentLayoutId(master.id);
const title=defineLayoutSlot(layout,{name:'Title',type:'title',index:0,position:{left:60,top:42,width:1160,height:84},style:{fontSize:'30pt',typeface:'Arial',color:'#FFFFFF',autoFit:'none',insets:0}});
function tx(s,v,b,size='22pt',bullets=false,name='Body',font='Arial'){
 const sh=s.shapes.add({name,geometry:'textbox',position:b,fill:'none',line:{fill:'none',width:0}});sh.text=bullets?makeNativeBulletParagraphs(v.split('\n'),{marginLeftPoints:22.5,hangingPoints:13.5,spaceAfterPoints:13}):v;sh.text.style={fontSize:size,typeface:font,color:'#FFFFFF',autoFit:'none',insets:0};return sh;
}
for(let i=0;i<specs.length;i++){
 const a=specs[i],cover=a.kind==='cover',s=cover?p.slides.add():p.slides.add({layoutId:layout.id});s.background.fill='#102638';
 if(cover){tx(s,a.title,{left:60,top:145,width:1160,height:180},'42pt',false,'Title');tx(s,a.body,{left:60,top:385,width:1120,height:210},'24pt');}
 else {fillLayoutSlot(s,title,a.title);
 if(a.kind==='divider'||a.kind==='closing')tx(s,a.body,{left:60,top:230,width:1120,height:300},'29pt');
 else if(a.image){const bytes=await fs.readFile('progress/E.26/screenshots/slides/'+a.image);s.images.add({blob:bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),contentType:'image/png',alt:'Detail of actual Chrome viewport showing fresh native verification output',fit:'contain',position:{left:60,top:155,width:1160,height:300}});tx(s,a.body,{left:60,top:485,width:1160,height:135},'22pt');tx(s,'Actual log-inspection capture after execution. R1/R2/R6. Full capture and native record in gallery.',{left:60,top:645,width:1120,height:24},'10.5pt',false,'Evidence reference');}
 else if(a.code){tx(s,a.body,{left:60,top:140,width:1160,height:250},'20pt',a.body.includes('\n'));tx(s,a.code,{left:60,top:445,width:1160,height:180},'15pt',false,'Command','Courier');}
 else tx(s,a.body,{left:60,top:150,width:1160,height:490},a.kind==='agenda'?'25pt':'21pt',a.kind!=='agenda');
 }
 s.speakerNotes.text=makeSpeakerNotesParagraphs({cues:['Explain only what the fresh native result proves. The combined application path remains unqualified. See the matching numbered walkthrough stage.'],sources:['progress/E.26/sprint_E.26_increment_demo.md','progress/E.26/sprint_E.26_tests.md','progress/E.26/remaining-requirements.md',...(a.sources||[])]});
 await fs.writeFile(`${dir}/slide-${i+1}.png`,new Uint8Array(await(await p.export({slide:s,format:'png',scale:1})).arrayBuffer()));
}
await fs.writeFile('progress/E.26/tests/slide-map.json',JSON.stringify(specs.map((v,i)=>({slide:i+1,title:v.title})),null,2));
await(await PresentationFile.exportPptx(p)).save(dir+'/candidate.pptx');
const rev=process.env.DECK_REVISION||'1';
await finalizePresentation({workspaceDir:root,candidatePath:dir+'/candidate.pptx',finalPath:dir+`/output/validated-${rev}.pptx`,pythonExecutable:process.env.PRESENTATION_PYTHON,integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],fontPolicy:{basis:'user_request',families:['Arial','Courier'],requestQuote:"Use Courier for directory trees, command listings and code blocks in this project's PPTX decks; keep the deck's existing typography for explanatory prose."},verifyArtifactToolImport:true,receiptPath:root+`/progress/E.26/tests/deck-validation-${rev}.json`});
await fs.copyFile(dir+`/output/validated-${rev}.pptx`,'progress/E.26/sprint_E.26_increment_demo.pptx');console.log('Built and checked',specs.length,'slides');
