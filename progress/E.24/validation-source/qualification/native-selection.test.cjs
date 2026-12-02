'use strict';
// Synthetic local-verifier contracts over actual captured APX bytes. Never Oracle/PR evidence.
const {test}=require('node:test'),assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const coreRoot=process.env.APXTEST_CORE_ROOT;if(!coreRoot)throw Error('Set APXTEST_CORE_ROOT to the existing E.22 verifier snapshot');
delete process.env.APXTEST_POLICY_REPO; // Isolate the temporary approved contract policy from host configuration.
const c=require(path.join(coreRoot,'lib/core.cjs')),version=require(path.join(coreRoot,'lib/version.cjs'));
const inputs=path.join(__dirname,'selection-inputs'),pins=JSON.parse(fs.readFileSync(path.join(inputs,'provenance.json')));
for(const f of pins.files)assert.equal(c.hash(fs.readFileSync(path.join(inputs,f.file))),f.sha256,'Native fixture identity '+f.file);
for(const [f,h]of Object.entries(pins.existingVerifierHashes))assert.equal(c.hash(fs.readFileSync(path.join(coreRoot,f))),h,'Existing verifier identity '+f);
const prefix='src/database/e24_owner/apex_apps/e24-qualify/';
const paths={page:prefix+'pages/p00001-home.apx',application:prefix+'application.apx',metadata:prefix+'.apex/apexlang.json',asset:prefix+'shared-components/static-files/icons/app-icon-32.png',added:prefix+'pages/p00010-fidelity-addition.apx'};
function fixture(t){
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'e24-selection-contract-')),root=path.join(dir,'repo'),out=path.join(dir,'synthetic-feedback');
 t.after(()=>fs.rmSync(dir,{recursive:true,force:true}));fs.mkdirSync(root);fs.mkdirSync(out);
 c.exec('git',['init','-b','main',root]);c.git(root,'config','user.email','contract@example.invalid');c.git(root,'config','user.name','Synthetic contract');
 for(const [key,name]of Object.entries({page:'page.apx',application:'application.apx',metadata:'metadata.json',asset:'asset.png'})){const p=path.join(root,paths[key]);fs.mkdirSync(path.dirname(p),{recursive:true});fs.copyFileSync(path.join(inputs,name),p);}
 fs.mkdirSync(path.join(root,'policy'));fs.copyFileSync(path.join(coreRoot,'policy/apxtest.json'),path.join(root,'policy/apxtest.json'));fs.copyFileSync(path.join(coreRoot,'.testignore'),path.join(root,'.testignore'));fs.writeFileSync(path.join(root,'README.md'),'Synthetic contract repo, actual native source bytes.\n');
 c.git(root,'add','.');c.git(root,'commit','-m','synthetic immutable contract baseline');const revision=c.git(root,'rev-parse','HEAD').trim(),ctx=c.context(root,revision),sel=c.selection(ctx,{all:true});
 const log='SYNTHETIC unit contract only. No Oracle invocation or authenticated provenance.\n';fs.writeFileSync(path.join(out,'execution.log'),log);
 const e={format:1,runId:'synthetic-native-format-contract',started:new Date().toISOString(),finished:new Date().toISOString(),environment:{synthetic:true},runner:c.runnerSnapshot(),runnerAfter:c.runnerSnapshot(),artifacts:{'execution.log':c.hash(log)},policy:{revision,sha256:ctx.policyHash},selection:sel,inputs:sel.inputs,afterInputs:sel.inputs,freshness:true,cleanup:true,databaseMatch:true,exitStatus:0,apxTest:version.identity(),tools:{node:process.version,apxTest:version.identity().version},results:{}};
 // Allowed metadata and generated JUnit exist only inside this explicit synthetic contract.
 for(const [name,allowed]of Object.entries(ctx.policy.supportedTools))e.tools[name]=allowed[0];
 for(const [suite,cfg]of Object.entries(ctx.policy.suites)){
  const discovered=cfg.inventory.map((logical,i)=>({id:'synthetic.'+suite+'.case'+i,logical,disabled:false}));
  const xml='<testsuite>'+discovered.map((_,i)=>'<testcase classname="synthetic.'+suite+'" name="case'+i+'"/>').join('')+'</testsuite>\n';fs.writeFileSync(path.join(out,suite+'.xml'),xml);
  e.results[suite]={report:suite+'.xml',sha256:c.hash(xml),discovered,counts:{tests:discovered.length,failures:0,errors:0,disabled:0}};
 }
 const file=path.join(out,'evidence.json');fs.writeFileSync(file,JSON.stringify(e));const options={root,policyRevision:revision,required:['e5','e6']};
 const baseline=c.verify(file,options);assert.equal(baseline.accepted,true,baseline.reasons.join('; '));
 assert.equal(c.verify(file,{...options,enforce:true}).accepted,false,'Synthetic local feedback must never satisfy authenticated enforcement');
 return {root,ctx,revision,file,options};
}
const cases=[
 ['embedded page code edit',f=>{const p=path.join(f.root,paths.page),s=fs.readFileSync(p,'utf8');assert(s.includes('secure_greetings.submit_request'));fs.writeFileSync(p,s.replace('secure_greetings.submit_request','secure_greetings.contract_broken_call'));}],
 ['actual captured page addition',f=>fs.copyFileSync(path.join(inputs,'new-page.apx'),path.join(f.root,paths.added))],
 ['page deletion',f=>fs.unlinkSync(path.join(f.root,paths.page))],
 ['page rename',f=>fs.renameSync(path.join(f.root,paths.page),path.join(f.root,prefix+'pages/p00001-renamed-home.apx'))],
 ['shared application definition edit',f=>{const p=path.join(f.root,paths.application),s=fs.readFileSync(p,'utf8');assert(s.includes('APP_NAME'));fs.writeFileSync(p,s.replace('APP_NAME','APP_NAME_CONTRACT'));}],
 ['binary asset byte edit',f=>{const p=path.join(f.root,paths.asset),b=fs.readFileSync(p);b[b.length-1]^=1;fs.writeFileSync(p,b);}],
 ['MMD metadata edit',f=>{const p=path.join(f.root,paths.metadata),v=JSON.parse(fs.readFileSync(p));v.contractProbe=true;fs.writeFileSync(p,JSON.stringify(v)+'\n');}]
];
for(const [name,mutate]of cases)test('native '+name+' selects both suites and rejects prior feedback',t=>{
 const f=fixture(t);mutate(f);assert(c.selection(f.ctx,{base:f.revision}).dirty.length>0);c.git(f.root,'add','.');c.git(f.root,'commit','-m','synthetic relevant native mutation');
 const selected=c.selection(f.ctx,{base:f.revision});assert.deepEqual(selected.suites,['e5','e6']);assert(selected.changed.some(x=>x.matches.every(m=>m.rules.some(r=>r.prefix==='src/'))));
 const decision=c.verify(f.file,f.options);assert.equal(decision.accepted,false);assert(decision.reasons.some(x=>x.includes('Relevant input paths/modes/contents changed')));
});
test('unrelated README commit preserves permitted local reuse, never authenticated acceptance',t=>{
 const f=fixture(t);fs.appendFileSync(path.join(f.root,'README.md'),'Documentation-only change.\n');c.git(f.root,'add','.');c.git(f.root,'commit','-m','unrelated docs');
 const selected=c.selection(f.ctx,{base:f.revision});assert.deepEqual(selected.suites,[]);assert(selected.changed[0].exclusion);
 assert.equal(c.verify(f.file,f.options).accepted,true);assert.equal(c.verify(f.file,{...f.options,enforce:true}).accepted,false);
});
