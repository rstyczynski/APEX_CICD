'use strict';
// Acceptance consumers inspect actual native/GitHub/Oracle receipts. They do not execute the delivery lifecycle.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),assert=require('node:assert/strict'),cp=require('node:child_process'),crypto=require('node:crypto');
const root=path.resolve(__dirname,'..'),r=path.join(root,'progress/E.25'),mode=process.argv[2];
const read=p=>JSON.parse(fs.readFileSync(p)),hash=b=>crypto.createHash('sha256').update(b).digest('hex'),file=p=>path.join(r,p),exec=(cmd,args,opt={})=>cp.execFileSync(cmd,args,{encoding:'utf8',maxBuffer:32*1024*1024,...opt});
function mixed(){
 const m=read(file('tests/mixed-native-limitation.json')),bundle=file('tests/mixed-native-history.bundle'),tmp=fs.mkdtempSync(path.join(os.tmpdir(),'e25-mixed-'));
 try{
  assert.equal(hash(fs.readFileSync(bundle)),m.bundleSha256);exec('git',['clone','--no-checkout',bundle,tmp]);
  const show=(rev,p)=>exec('git',['-C',tmp,'show',rev+':'+p]);
  const app='src/database/e24_target/apex_apps/e24-qualify/',classic='src/database/e24_target/apex_apps/f812103/f812103.sql';
  assert.match(show(m.revisions['hello-classic'],classic),/p_step_title=>'E25 Hello classic contribution'/);
  assert(!show(m.revisions['hello-classic'],classic).includes('WORLD_ENTRIES.E25_WORLD'));
  assert.match(show(m.revisions['world-apexlang'],app+'shared-components/lovs/world-entries-entry-text.apx'),/name: WORLD_ENTRIES.E25_WORLD/);
  assert.match(show(m.revisions['world-apexlang'],app+'pages/p00001-home.apx'),/title: Secure greetings/);
  const classicCfg=JSON.parse(show(m.revisions['hello-classic'],'.dbtools/project.config.json')),apxCfg=JSON.parse(show(m.revisions['world-apexlang'],'.dbtools/project.config.json'));
  assert.equal(classicCfg.sqlcl.version,'26.3.2.0');assert.equal(apxCfg.sqlcl.version,'26.3.2.0');assert.equal(classicCfg.apex.apexlang,false);assert.equal(apxCfg.apex.apexlang,true);
  for(const name of ['mixed-classic-stage-verify.log','mixed-apexlang-stage-verify.log'])assert.match(fs.readFileSync(file('tests/'+name),'utf8'),/Errors:\s+0/);
  assert.match(fs.readFileSync(file('tests/mixed-combined-classic-mode-verify.log'),'utf8'),/Apex file missing:[\s\S]*e24-qualify.sql/);
  assert.match(fs.readFileSync(file('tests/mixed-combined-apexlang-mode-verify.log'),'utf8'),/Apex file missing: f812103\//);
  assert.match(fs.readFileSync(file('tests/mixed-native-restage-verify.log'),'utf8'),/Errors:\s+1/);
  const overlap=fs.readFileSync(file('tests/mixed-overlap-verify.log'),'utf8');assert.match(overlap,/Validation successful/);assert.match(overlap,/source and staged payload hashes differ/);assert.match(overlap,/Errors:\s+2/);
  assert.match(show(m.overlapRevision,app+'pages/p00001-home.apx'),/E25 World overlapping title/);
  const graph=show(m.revisions['mixed-review'],'dist/releases/apex/apex.changelog.xml');assert(graph.includes('f812103/f812103.xml'));assert(graph.includes('e24-qualify/e24-qualify.xml'));
  assert.equal(m.sameApplication,true);assert.equal(m.application,812103);assert.equal(m.coexistenceQualified,false);assert.equal(m.conflictProtectionQualified,false);assert.equal(m.acceptedRelease,false);
  console.log('PASS independently staged native classic/APEXlang sources; same-app stale states; both combined-mode refusals and stale APX payload refusal; no coexistence/protection claim');
 }finally{fs.rmSync(tmp,{recursive:true,force:true});}
}
if(mode==='mixed')mixed();else throw Error('Pending actual E.25 '+mode+' evidence implementation');
