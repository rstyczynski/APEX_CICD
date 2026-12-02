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
const controller=path.join(root,'.local-apex/e25-approved-controller');
function evidence(role){const m=read(file('tests/executions.json')),x=m[role],d=file(x.directory);return {m,x,d,e:read(path.join(d,'authenticated-evidence-'+x.run,'evidence.json')),native:path.join(d,'native-e24-'+x.run),expected:role==='release'?m.releaseCandidate:m.candidate,report:path.join(d,'authenticated-evidence-'+x.run,'evidence.json')};}
function verify(role,tmp,extra=[]){const q=evidence(role),args=[path.join(controller,'bin/apxTest.cjs'),'verify','--evidence',q.report,'--required','e5,e6','--enforce',...extra];return cp.spawnSync(process.execPath,args,{encoding:'utf8',timeout:120000,env:{...process.env,APXTEST_ROOT:tmp,APXTEST_POLICY_REPO:controller,APXTEST_POLICY_COMMIT:q.m.controller,APXTEST_EXPECTED_ORIGIN:JSON.stringify(q.e.origin),APXTEST_TRUST:path.join(root,q.m.trust)}});}
function checkCounts(e){assert.equal(e.exitStatus,0);assert.equal(e.cleanup,true);assert.equal(e.databaseMatch,true);assert.equal(e.freshness,true);assert.deepEqual(e.results.e5.counts,{tests:6,failures:0,errors:0,disabled:0});assert.deepEqual(e.results.e6.counts,{tests:10,failures:0,errors:0,disabled:0});}
function withSource(q,work){const t=fs.mkdtempSync(path.join(os.tmpdir(),'e25-native-'));try{exec('git',['clone','--no-checkout',path.join(q.native,'native-project.bundle'),t]);exec('git',['-C',t,'checkout','--detach',q.e.selection.candidate]);const ps=exec('git',['-C',t,'rev-list','--parents','-n','1','HEAD']).trim().split(' ');assert.deepEqual(ps.slice(1),[q.m.controller,q.m.head]);work(t);}finally{fs.rmSync(t,{recursive:true,force:true});}}
function cleanup(){
 for(const role of ['fault','clean']){const q=evidence(role);checkCounts(q.e);assert.equal(q.e.selection.candidate,q.m.candidate);assert.equal(q.e.policy.revision,q.m.controller);
  const state=JSON.parse(exec('gh',['api',`repos/${q.m.repository}/actions/runs/${q.x.run}`]));assert.equal(state.conclusion,role==='fault'?'failure':'success');
  const jobs=JSON.parse(exec('gh',['api',`repos/${q.m.repository}/actions/runs/${q.x.run}/jobs`])).jobs;
  const oracle=jobs.find(j=>j.name==='Native PROJECT and actual CLI'),gate=jobs.find(j=>j.name==='Testing');assert(oracle&&gate);
  assert.equal(oracle.steps.find(v=>v.name==='Remove private profiles and disposable database').conclusion,role==='fault'?'failure':'success');
  assert.equal(gate.steps.find(v=>v.name==='Verify authenticated evidence with reusable action').conclusion,'success');
  assert.equal(gate.steps.find(v=>v.name==='Require successful native execution and platform cleanup').conclusion,role==='fault'?'failure':'success');
  assert.equal(gate.conclusion,role==='fault'?'failure':'success');
  const statuses=JSON.parse(exec('gh',['api',`repos/${q.m.repository}/commits/${q.m.head}/statuses`]));assert(statuses.some(v=>v.context==='Testing'&&v.state===(role==='fault'?'failure':'success')&&v.target_url.endsWith('/'+q.x.run)));
  assert.equal(fs.readFileSync(path.join(q.d,'raw-evidence-'+q.x.run,'evidence.json'),'utf8'),fs.readFileSync(q.report,'utf8'),'Passing raw report retained unchanged before cleanup');
  assert.equal(fs.existsSync(path.join(q.native,'platform-cleanup-injected-failure.txt')),role==='fault');
  withSource(q,t=>{const decision=verify(role,t);assert.equal(decision.status,0,decision.stdout+decision.stderr);assert.match(decision.stdout,/authenticated GitHub-hosted workflow evidence/);});
  console.log('PASS actual '+role+' run '+q.x.run+': sixteen real Oracle cases, raw/auth report retained, signature valid, upstream result and Testing status propagated');
 }
 assert.match(fs.readFileSync(file('tests/cleanup-failure-merge-refused.log'),'utf8'),/policy prohibits the merge/);
}
function stories(){
 const q=evidence('release');checkCounts(q.e);withSource(q,t=>{assert.equal(verify('release',t).status,0);const page=path.join(t,'src/database/e24_owner/apex_apps/e24-qualify/pages/p00001-home.apx');fs.appendFileSync(page,'\n// relevant pending edit\n');const stale=verify('release',t);assert.equal(stale.status,1,stale.stdout+stale.stderr);console.log('PASS current-candidate relevant source edit rejects genuine prior evidence');});
 assert.match(fs.readFileSync(file('tests/native-browser-assertions.log'),'utf8'),/PASS exact allowed browser pair, no duplicate pair, no denied request\/audit, replay page identity/);
 const story=fs.readFileSync(file('story-selection.md'),'utf8');for(const n of ['S1','S2','S3','S4','S5'])assert(story.includes('## '+n));for(const p of ['progress/E.5/tests/native-release.json','progress/E.6/tests/native-release.json','progress/E.21/tests/authenticated-release/evidence.json'])assert(read(file('tests/historical-sources.json')).some(v=>v.path===p&&v.sha256===hash(fs.readFileSync(path.join(root,p)))));
 const ret=read(file('tests/retention-final.json'));assert.equal(ret.candidate,q.m.releaseCandidate);assert.equal(ret.exactRetainedRowsMatch,true);assert.equal(ret.browserPairPreserved,true);assert.deepEqual(ret.identity,['E24_TARGET','E25PDB']);assert.equal(ret.retainedRows.length,20);
 assert.equal(q.e.selection.candidate,q.expected);
 console.log('PASS actual browser/database story, five nonduplicated selections and source-linked historical comparisons, actual new-candidate retained rows');
}
function native(){
 const q=evidence('release');withSource(q,t=>{const commit=fs.readFileSync(path.join(q.native,'native-project-commit.txt'),'utf8').trim();assert.equal(exec('git',['-C',t,'rev-parse',commit+'^']).trim(),q.expected);assert.equal(exec('git',['-C',t,'diff','--name-only',q.expected,commit,'--','src']).trim(),'');
  const zip=path.join(q.native,'e24-cli-0.2.0.zip'),members=exec('unzip',['-Z1',zip]).trim().split('\n').filter(v=>!v.endsWith('/')).sort(),expected=exec('git',['-C',t,'ls-tree','-r','--name-only',commit,'--','dist']).trim().split('\n').map(v=>v.slice(5)).sort();assert.deepEqual(members,expected);
  for(const name of members){const a=cp.execFileSync('unzip',['-p',zip,name]),b=cp.execFileSync('git',['-C',t,'show',commit+':dist/'+name]);assert.equal(hash(a),hash(b),name);}
  const baseline=read(path.join(q.native,'source-baseline.json')),app=read(path.join(q.native,'apex-match.json'));assert.equal(baseline.source,q.expected);assert.equal(app.source,q.expected);assert.equal(app.allNativeFilesMatch,true);assert.equal(app.files.length,23);for(const r of Object.values(q.e.results)){assert.equal(r.definitionBefore,baseline.sha256);assert.equal(r.definitionAfter,baseline.sha256);assert.equal(r.expectedDefinition,baseline.sha256);assert.equal(r.archiveSha256,hash(fs.readFileSync(zip)));}
  assert.equal(fs.readFileSync(path.join(q.native,'sqlcl-version.txt'),'utf8').trim(),'SQLcl: Release 26.3.2.0 Production Build: 26.3.2.330.1443');
  const ret=read(file('tests/retention-final.json'));assert.equal(ret.archiveSha256,hash(fs.readFileSync(zip)));assert.equal(ret.definitionMatches,true);assert.equal(ret.actual,baseline.sha256);assert.equal(ret.exactRetainedRowsMatch,true);assert.equal(ret.browserPairPreserved,true);assert.equal(ret.nativeRepeat,true);
  const localCapture=read(file('tests/replay-final-capture.json'));assert.equal(localCapture.source,q.expected);assert.equal(localCapture.allNativeFilesMatch,true);assert.deepEqual(localCapture.files,app.files);
  assert.match(fs.readFileSync(file('tests/replay-final-repeat.log'),'utf8'),/Run:\s+0/);assert.match(fs.readFileSync(path.join(q.native,'platform-cleanup.txt'),'utf8'),/removed/);
  console.log('PASS '+members.length+' exact native archive members, candidate source, 23 captured app files, independent Oracle definitions, twenty retained pairs and safe zero-change repeat');
 });
}
function handover(){
 const comparison=fs.readFileSync(file('comparison.md'),'utf8');for(const word of ['Unknown','26.3.2.330.1443','25.4.1.022.0618','coexistence','sample'])assert(comparison.includes(word),word);
 exec('python3',[file('check_links.py')]);const qa=read(file('tests/handover-qa.json'));assert.equal(qa.galleryRendered,true);assert.equal(qa.navigationExercised,true);assert.equal(qa.screenshotReadability,true);assert.equal(qa.walkthroughRehearsed,true);assert.equal(qa.allSlidesInspected,true);assert.equal(qa.presentationSha256,hash(fs.readFileSync(file('sprint_E.25_increment_demo.pptx'))));assert.equal(qa.archiveReadableVerified,true);
 console.log('PASS source-linked comparison, rendered gallery/navigation, actual walkthrough rehearsal, full-slide readable review and paired archive integrity');
}
if(mode==='mixed')mixed();else if(mode==='cleanup')cleanup();else if(mode==='stories')stories();else if(mode==='native')native();else if(mode==='handover')handover();else throw Error('Unknown replay evidence mode');
