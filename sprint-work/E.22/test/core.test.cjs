'use strict';
// Synthetic verifier contracts only. Actual Oracle and hosted behavior is tested separately.
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),os=require('node:os'),crypto=require('node:crypto');
const c=require('../lib/core.cjs'),{execute:action}=require('../action/index.cjs');
function fixture(){const root=fs.mkdtempSync(path.join(os.tmpdir(),'apxtest-contract-')),out=fs.mkdtempSync(path.join(os.tmpdir(),'apxtest-report-'));
 c.exec('git',['init','-b','main',root]);c.git(root,'config','user.email','contract@example.invalid');c.git(root,'config','user.name','contract');
 fs.mkdirSync(path.join(root,'.github/workflows'),{recursive:true});fs.writeFileSync(path.join(root,'.github/workflows/testing.yml'),'synthetic approved workflow');
 fs.mkdirSync(path.join(root,'policy'));fs.mkdirSync(path.join(root,'app'));fs.writeFileSync(path.join(root,'app/api.sql'),'source');fs.writeFileSync(path.join(root,'README.md'),'docs');
 const policy={shared:['policy/','.testignore','.github/'],suites:{e5:{logicalSchema:'E5_TEST',selector:'E5_TEST:e5.entries',scope:['app/'],inventory:['E5_TEST.P.ONE']}}};
 fs.writeFileSync(path.join(root,'policy/apxtest.json'),JSON.stringify(policy));fs.writeFileSync(path.join(root,'.testignore'),'*.md\ndocs/\n');c.git(root,'add','.');c.git(root,'commit','-m','baseline');const revision=c.git(root,'rev-parse','HEAD').trim();c.git(root,'config','apxtest.policyRevision',revision);
 const ctx=c.context(root,revision),sel=c.selection(ctx,{all:true});const xml='<testsuites><testsuite tests="1"><testcase classname="actual.p" name="one"/></testsuite></testsuites>\n';fs.writeFileSync(path.join(out,'e5.xml'),xml);
 fs.writeFileSync(path.join(out,'execution.log'),'Synthetic contract log');
 const e={runner:c.runnerSnapshot(),runnerAfter:c.runnerSnapshot(),artifacts:{'execution.log':c.hash('Synthetic contract log')},format:1,runId:'synthetic-contract',started:new Date().toISOString(),finished:new Date().toISOString(),policy:{revision,sha256:ctx.policyHash},selection:sel,inputs:sel.inputs,afterInputs:sel.inputs,freshness:true,cleanup:true,databaseMatch:true,exitStatus:0,apxTest:require('../lib/version.cjs').identity(),tools:{node:process.version,apxTest:require('../lib/version.cjs').identity().version},environment:{synthetic:true},results:{e5:{counts:{tests:1,failures:0,errors:0,disabled:0},report:'e5.xml',sha256:c.hash(xml),discovered:[{id:'actual.p.one',logical:'E5_TEST.P.ONE',disabled:false}]}}};
 const file=path.join(out,'evidence.json'),save=()=>fs.writeFileSync(file,JSON.stringify(e));save();return {root,out,ctx,revision,e,file,save};}
function commit(f){c.git(f.root,'add','.');c.git(f.root,'commit','-m','candidate');}
function check(f){return c.verify(f.file,{root:f.root,policyRevision:f.revision,required:['e5']});}
test('valid synthetic feedback; README-only commit preserves scoped identity',()=>{const f=fixture();assert.equal(check(f).accepted,true);fs.appendFileSync(path.join(f.root,'README.md'),'changed');commit(f);assert.equal(check(f).accepted,true);});
for(const kind of ['modified','staged','new','deleted','renamed','mode'])test('reject scoped '+kind,()=>{const f=fixture(),p=path.join(f.root,'app/api.sql');if(kind==='modified'||kind==='staged'){fs.appendFileSync(p,'changed');if(kind==='staged')c.git(f.root,'add','.');}if(kind==='new')fs.writeFileSync(path.join(f.root,'app/new.sql'),'new');if(kind==='deleted')fs.unlinkSync(p);if(kind==='renamed')fs.renameSync(p,path.join(f.root,'app/renamed.sql'));if(kind==='mode')fs.chmodSync(p,0o755);assert.equal(check(f).accepted,false);});
for(const kind of ['report','partial','missing','disabled','failed','cleanup','dbmatch','freshness','reduced','cancelled'])test('refuse '+kind,()=>{const f=fixture();if(kind==='report')fs.appendFileSync(path.join(f.out,'e5.xml'),'tampered');if(kind==='partial')f.e.selection.partial=true;if(kind==='missing')delete f.e.results.e5;if(kind==='disabled')f.e.results.e5.discovered[0].disabled=true;if(kind==='failed'||kind==='cancelled')f.e.exitStatus=1;if(kind==='cleanup')f.e.cleanup=false;if(kind==='dbmatch')f.e.databaseMatch=false;if(kind==='freshness')f.e.afterInputs=[];if(kind==='reduced')f.e.results.e5.discovered=[];f.save();assert.equal(check(f).accepted,false);});
test('native XML outcomes and zero inventory',()=>{assert.equal(c.report('<testsuite><testcase classname="a" name="b"><failure>x</failure></testcase></testsuite>')[0].failed,true);assert.throws(()=>c.report('<testsuite tests="0"/>'));assert.throws(()=>c.report('<!DOCTYPE x><x/>'));});
test('deterministic mergebase selection deduplicates and reports exclusions',()=>{const f=fixture();fs.appendFileSync(path.join(f.root,'app/api.sql'),'new');fs.appendFileSync(path.join(f.root,'README.md'),'docs');commit(f);const a=c.selection(f.ctx,{base:f.revision}),b=c.selection(f.ctx,{base:f.revision});assert.deepEqual(a,b);assert.deepEqual(a.suites,['e5']);assert.equal(a.mergeBase,f.revision);assert.equal(a.changed.find(x=>x.path==='README.md').exclusion.rule,'*.md');});
test('unmapped refuses and candidate policy cannot authorize itself',()=>{const f=fixture();fs.writeFileSync(path.join(f.root,'unknown.txt'),'unmapped');assert.throws(()=>c.selection(f.ctx,{base:f.revision}),/Unmapped/);fs.appendFileSync(path.join(f.root,'.testignore'),'unknown.txt\n');assert.throws(()=>c.context(f.root,f.revision),/independent approval/);});
test('Git-ignore conflict with dependency refuses',()=>{const f=fixture();fs.appendFileSync(path.join(f.root,'.testignore'),'app/\n');commit(f);const ctx=c.context(f.root,c.git(f.root,'rev-parse','HEAD').trim());fs.appendFileSync(path.join(f.root,'app/api.sql'),'changed');assert.throws(()=>c.selection(ctx,{base:f.revision}),/conflicts/);});
// Provider subprocess is mocked here. Only the real hosted matrix establishes Sigstore behavior.
for(const kind of ['valid','stale','tampered','incomplete','unauthorized'])test('same CLI and action decision with mocked provider: '+kind,()=>{
 const f=fixture(),origin={repository:'owner/repo',workflow:'.github/workflows/testing.yml',controller:f.revision,run:'123',candidate:f.e.selection.candidate,workflowSha:f.revision};
 f.e.origin=origin;if(kind==='incomplete')delete f.e.results.e5;f.save();
 const cert={runnerEnvironment:'github-hosted',buildSignerDigest:f.revision,sourceRepositoryURI:'https://github.com/owner/repo',buildSignerURI:'https://github.com/owner/repo/.github/workflows/'+(kind==='unauthorized'?'unauthorized.yml':'testing.yml')+'@refs/heads/main',runInvocationURI:'https://github.com/owner/repo/actions/runs/123/attempts/1'};
 const bundle={subject: c.hash(fs.readFileSync(f.file)),verificationResult:{signature:{certificate:cert}}};fs.writeFileSync(f.file+'.sigstore.json',JSON.stringify(bundle));
 const mock=path.join(f.out,'mock-gh.cjs');fs.writeFileSync(mock,`#!/usr/bin/env node
const fs=require('fs'),crypto=require('crypto'),a=process.argv.slice(2),file=a[2],b=JSON.parse(fs.readFileSync(a[a.indexOf('--bundle')+1]));if(crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex')!==b.subject)process.exit(1);console.log(JSON.stringify([b]));
`);fs.chmodSync(mock,0o755);
 const trust=path.join(f.out,'trust.json');fs.writeFileSync(trust,JSON.stringify({backend:'github-attestation',ghCommand:mock,repository:origin.repository,workflow:origin.workflow,controllers:[f.revision],workflowBlobs:[c.git(f.root,'rev-parse',f.revision+':.github/workflows/testing.yml').trim()]}));
 if(kind==='stale')fs.appendFileSync(path.join(f.root,'app/api.sql'),'stale');if(kind==='tampered')fs.appendFileSync(f.file,' ');
 const input={evidence:f.file,root:f.root,policy:f.revision,trust,origin:JSON.stringify(origin),required:'e5'},a=action(input);
 const run=require('node:child_process').spawnSync(process.execPath,[path.resolve(__dirname,'../bin/apxTest.cjs'),'verify','--evidence',f.file,'--enforce','--required','e5'],{encoding:'utf8',env:{...process.env,APXTEST_ROOT:f.root,APXTEST_POLICY_COMMIT:f.revision,APXTEST_TRUST:trust,APXTEST_EXPECTED_ORIGIN:JSON.stringify(origin)}});
 assert.equal(a.accepted,kind==='valid',a.reasons.join('; '));assert.equal(run.status===0,a.accepted,run.stderr+run.stdout);
});

test('renames report deletion and addition under immutable baseline',()=>{const f=fixture();fs.renameSync(path.join(f.root,'app/api.sql'),path.join(f.root,'app/renamed.sql'));commit(f);const sel=c.selection(f.ctx,{base:f.revision});assert.deepEqual(sel.changed.map(x=>[x.status,x.path]),[['D','app/api.sql'],['A','app/renamed.sql']]);assert.equal(sel.changed[0].matches[0].rules[0].location,'policy/apxtest.json#/suites/e5/scope/0');});

for(const flag of ['--assume-unchanged','--skip-worktree'])for(const kind of ['content','mode','deletion'])test('direct committed comparison catches '+flag+' '+kind,()=>{
 const f=fixture(),p=path.join(f.root,'app/api.sql');c.git(f.root,'update-index',flag,'app/api.sql');
 if(kind==='content')fs.appendFileSync(p,'hidden');if(kind==='mode')fs.chmodSync(p,0o755);if(kind==='deletion')fs.unlinkSync(p);
 const sel=c.selection(f.ctx,{base:f.revision});assert.deepEqual(sel.suites,['e5']);assert(sel.dirty.includes('app/api.sql'));
 // Even forged local feedback with current working bytes must disagree with its recorded commit.
 f.e.inputs=sel.inputs;f.e.afterInputs=sel.inputs;f.save();assert.equal(check(f).accepted,false);
 const a=action({evidence:f.file,root:f.root,policy:f.revision,required:'e5',origin:'null'});assert.equal(a.accepted,false);assert(a.reasons.some(r=>r.includes('recorded committed source')));
 const run=require('node:child_process').spawnSync(process.execPath,[path.resolve(__dirname,'../bin/apxTest.cjs'),'run','--all','--out',path.join(f.out,'not-run')],{encoding:'utf8',env:{...process.env,APXTEST_ROOT:f.root,APXTEST_POLICY_COMMIT:f.revision}});
 assert.equal(run.status,1);assert.match(run.stderr,/Commit relevant/);assert(!fs.existsSync(path.join(f.out,'not-run')));
});
test('index-only change is rejected even after worktree restored',()=>{const f=fixture(),p=path.join(f.root,'app/api.sql');fs.writeFileSync(p,'staged');c.git(f.root,'add','app/api.sql');fs.writeFileSync(p,'source');assert(c.selection(f.ctx,{all:true}).dirty.includes('app/api.sql'));assert.equal(check(f).accepted,false);});
test('recorded evidence must match its original committed inputs',()=>{const f=fixture();f.e.selection.candidate='0'.repeat(40);f.save();assert.equal(check(f).accepted,false);});

test('new scoped broken symlink participates in run, verify and action membership',()=>{
 const f=fixture(),file='app/new-broken.sql';fs.symlinkSync('absent-source.sql',path.join(f.root,file));
 assert.equal(fs.existsSync(path.join(f.root,file)),false);assert.equal(fs.lstatSync(path.join(f.root,file)).isSymbolicLink(),true);
 const sel=c.selection(f.ctx,{base:f.revision});assert.deepEqual(sel.suites,['e5']);assert(sel.dirty.includes(file));assert(sel.inputs.some(x=>x.path===file&&x.mode==='120000'&&x.sha256===c.hash('absent-source.sql')));
 assert.equal(check(f).accepted,false);const a=action({evidence:f.file,root:f.root,policy:f.revision,required:'e5',origin:'null'});assert.equal(a.accepted,false);assert(a.reasons.some(x=>x.includes('Relevant input paths/modes/contents changed')));
 const run=require('node:child_process').spawnSync(process.execPath,[path.resolve(__dirname,'../bin/apxTest.cjs'),'run','--all','--out',path.join(f.out,'not-run')],{encoding:'utf8',env:{...process.env,APXTEST_ROOT:f.root,APXTEST_POLICY_COMMIT:f.revision}});assert.equal(run.status,1);assert.match(run.stderr,/Commit relevant/);assert(!fs.existsSync(path.join(f.out,'not-run')));
});
function refusesCommittedLink(f,file){
 assert.throws(()=>c.selection(f.ctx,{all:true}),new RegExp('Unsupported scoped Git mode 120000: '+file));
 const {spawnSync}=require('node:child_process'),out=path.join(f.out,'must-not-run'),head=c.git(f.root,'rev-parse','HEAD').trim();
 const run=spawnSync(process.execPath,[path.resolve(__dirname,'../bin/apxTest.cjs'),'run','--all','--out',out],{encoding:'utf8',env:{...process.env,APXTEST_ROOT:f.root,APXTEST_POLICY_COMMIT:f.revision}});
 assert.equal(run.status,1);assert.match(run.stderr,/Unsupported scoped Git mode 120000/);assert(!fs.existsSync(out));assert.equal(c.git(f.root,'rev-parse','HEAD').trim(),head);
 const wrapped=spawnSync(process.execPath,[path.resolve(__dirname,'../action/index.cjs')],{encoding:'utf8',env:{...process.env,INPUT_EVIDENCE:f.file,INPUT_ROOT:f.root,INPUT_POLICY:f.revision,INPUT_REQUIRED:'e5',INPUT_ORIGIN:'null'}});
 assert.equal(wrapped.status,1);assert.match(wrapped.stderr,/Unsupported scoped Git mode 120000/);
}
test('committed scoped file symlinks are refused rather than trusting unbound target bytes',()=>{
 const f=fixture(),file='app/committed-link.sql';fs.symlinkSync('../README.md',path.join(f.root,file));commit(f);refusesCommittedLink(f,file);
});
test('scope directory boundary includes and refuses a committed directory symlink',()=>{
 const f=fixture();fs.mkdirSync(path.join(f.root,'docs'));fs.renameSync(path.join(f.root,'app'),path.join(f.root,'docs/app'));fs.symlinkSync('docs/app',path.join(f.root,'app'));commit(f);
 fs.appendFileSync(path.join(f.root,'docs/app/api.sql'),'uncommitted production bytes outside the declared scope');
 assert.equal(fs.lstatSync(path.join(f.root,'app/api.sql')).isSymbolicLink(),false);assert.equal(fs.lstatSync(path.join(f.root,'app')).isSymbolicLink(),true);
 refusesCommittedLink(f,'app');
});
