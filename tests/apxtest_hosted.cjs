'use strict';
// Revalidate real hosted receipts. This reader does not rerun Oracle or authorize a different candidate.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{execFileSync}=require('node:child_process');
const c=require('../sprint-work/E.21/lib/core.cjs'),{authenticate}=require('../sprint-work/E.21/lib/auth.cjs');
const ledgerFile=path.resolve(process.env.APXTEST_HOSTED_LEDGER||'progress/E.21/tests/hosted-ledger.json'),dir=path.dirname(ledgerFile),ledger=c.read(ledgerFile),trust=path.join(dir,'trust.json'),source=process.env.APXTEST_FIXTURE_REPO;
assert(source,'APXTEST_FIXTURE_REPO is required for immutable policy/workflow lookup');
const gh=args=>JSON.parse(execFileSync('gh',args,{encoding:'utf8',timeout:120000,maxBuffer:64*1024*1024}));
const receipts=[];
for(const [name,r] of Object.entries(ledger.runs)){
 assert(r.id,name+' has no actual run identity');const run=gh(['api',`repos/${ledger.repository}/actions/runs/${r.id}`]);assert.equal(run.status,'completed',name);assert.equal(run.conclusion,r.expected,name);
 const jobs=gh(['api',`repos/${ledger.repository}/actions/runs/${r.id}/jobs?per_page=100`]).jobs;
 const step=(job,name)=>job.steps.find(s=>s.name===name)?.conclusion==='success';
 if(name==='equivalence'){
  assert.equal(jobs.length,5);for(const variant of ['valid','stale','tampered','incomplete','unauthorized']){const job=jobs.find(j=>j.name===`equivalent (${variant})`);assert(job&&job.conclusion==='success',variant);assert(step(job,'Assert equivalent decisions'),variant);}
  receipts.push({name,run:r.id,proof:'Actual CLI/action valid and four refusal decisions, including native unauthorized-workflow attestation'});continue;
 }
 const file=path.join(dir,r.artifact,'evidence.json'),e=c.read(file);
 if(r.expected==='failure'){
  assert(e.exitStatus!==0&&e.cleanup===true);const cases=Object.values(e.results).flatMap(x=>c.report(fs.readFileSync(path.join(path.dirname(file),x.report),'utf8')));assert(cases.some(t=>t.failed),'No real failing native assertion');assert(jobs.find(j=>j.name==='Native utPLSQL candidate')?.conclusion==='failure');assert(jobs.find(j=>j.name==='Testing')?.conclusion==='failure');
  receipts.push({name,run:r.id,proof:'Actual native assertion failure, nonzero propagation and failed required Testing'});continue;
 }
 const oracle=jobs.find(j=>j.name==='Native utPLSQL candidate'),testing=jobs.find(j=>j.name==='Testing');assert(oracle&&oracle.conclusion==='success',name);assert(testing&&testing.conclusion==='success',name);assert(step(testing,'Verify authenticated evidence with reusable action'),name);assert(step(testing,'Attest native evidence using GitHub OIDC identity'),name);
 assert.equal(e.selection.candidate,r.candidate,name);assert.equal(e.selection.base,e.selection.all?r.candidate:r.base,name);assert.equal(e.policy.revision,ledger.controller,name);assert(e.freshness&&e.cleanup&&e.databaseMatch&&e.exitStatus===0,name);assert.deepEqual(e.inputs,e.afterInputs);assert.deepEqual(e.runner,e.runnerAfter);
 const ctx=c.context(source,ledger.controller),origin={repository:ledger.repository,workflow:'.github/workflows/testing.yml',controller:ledger.controller,run:String(r.id),candidate:r.candidate,workflowSha:r.workflowSha};
 authenticate(file,e,ctx,{trust,expectedOrigin:origin});
 for(const suite of r.required){const x=e.results[suite];assert(x,suite);const report=fs.readFileSync(path.join(path.dirname(file),x.report),'utf8');assert.equal(c.hash(report),x.sha256);const tests=c.report(report);assert(tests.length>0&&tests.every(t=>!t.failed&&!t.error&&!t.disabled));assert.equal(tests.length,x.discovered.length);for(const id of ctx.policy.suites[suite].inventory)assert(x.discovered.some(t=>t.logical.toLowerCase()===id.toLowerCase()),id);}
 if(name.endsWith('recovery')){
  assert(step(testing,'Verify selective evidence with same reusable action'));const f=c.read(path.join(dir,r.artifact+'-feedback','evidence.json'));assert.deepEqual(f.selection.suites,[name.startsWith('e5')?'e5':'e6']);assert(f.cleanup&&f.databaseMatch&&f.exitStatus===0);
 }
 if(name==='release'){
  const native=jobs.find(j=>j.name==='Native release qualification / qualify');assert(native&&native.conclusion==='success');
  for(const s of ['Export initial API source natively','Developer apxTest before native staging','Stage initial native changes','Verify initial native project','Package initial release natively','Execute full apxTest against native fresh installation','Execute full apxTest against native upgraded target','Execute full apxTest after native repeat','Remove private inputs and disposable database'])assert(step(native,s),s);
  for(const phase of ['fresh','upgrade','repeat']){const n=c.read(path.join(dir,'native-release',phase+'-apxTest/evidence.json'));assert(n.cleanup&&n.databaseMatch&&n.exitStatus===0&&n.environment.nativeProjectCommit);assert.equal(n.tools.sqlcl,'25.4.1.022.0618');assert.equal(n.selection.candidate,r.candidate);assert(Object.keys(n.results).length===2);}
  const preserved=fs.readFileSync(path.join(dir,'native-release/retained-after-final-tests.txt'),'utf8');assert(preserved.includes('E21_E5: twenty complete retained rows')&&preserved.includes('E21_E6: twenty complete retained rows'));
 }
 receipts.push({name,run:r.id,candidate:r.candidate,proof:'Actual native execution, approved OIDC workflow certificate, complete native reports and shared verifier action'});
}
for(const branch of ['develop','main']){const protection=gh(['api',`repos/${ledger.repository}/branches/${branch}/protection`]);assert.equal(protection.required_status_checks.strict,true);assert(protection.required_status_checks.contexts.includes('Testing'));assert.equal(protection.enforce_admins.enabled,true);}
fs.writeFileSync(process.env.APXTEST_HOSTED_REVALIDATION_OUT||path.join(dir,'hosted-revalidation.json'),JSON.stringify({verified:new Date().toISOString(),receipts,scope:'Revalidation of actual immutable run/artifact records; not new Oracle execution and not authorization of another candidate'},null,2)+'\n');console.log('PASS actual hosted E5/E6 assertion/recovery, selective/bulk/manual/integration/release, native migration qualification and CLI/action attestation matrix');
