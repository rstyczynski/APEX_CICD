'use strict';
// Test consumers of real native artifacts and the existing CLI. No pipeline scheduler.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),assert=require('node:assert/strict'),{spawnSync,execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),controller=execFileSync(process.execPath,[path.join(__dirname,'apexlang_source.cjs')],{encoding:'utf8'}).trim();
const c=require(path.join(controller,'lib/core.cjs')),read=p=>JSON.parse(fs.readFileSync(p)),manifest=read(path.join(root,'progress/E.24/tests/qualification/manifest.json'));
const mode=process.argv[2],temp=fs.mkdtempSync(path.join(os.tmpdir(),'e24-real-')),records=[];
function full(p){return path.resolve(root,p);}
function checkout(item,name){const dir=path.join(temp,name);c.exec('git',['clone','--no-checkout',full(item.bundle),dir]);c.git(dir,'checkout','--detach',item.candidate);assert.equal(c.git(dir,'rev-parse','HEAD').trim(),item.candidate);const parents=c.git(dir,'rev-list','--parents','-n','1','HEAD').trim().split(' ');assert.deepEqual(parents.slice(1),[item.base,item.head],'Actual proposed merge parents');return dir;}
function cli(args,source,item){return spawnSync(process.execPath,[path.join(controller,'bin/apxTest.cjs'),...args],{encoding:'utf8',timeout:120000,env:{...process.env,APXTEST_ROOT:source,APXTEST_POLICY_REPO:controller,APXTEST_POLICY_COMMIT:item.controller,APXTEST_TRUST:full(manifest.trust),APXTEST_EXPECTED_ORIGIN:JSON.stringify(item.origin)}});}
function verify(item,source,enforce=true){const args=['verify','--evidence',full(item.evidence),'--required','e5,e6'];if(enforce)args.push('--enforce');return cli(args,source,item);}
function checkArtifact(item){const e=read(full(item.evidence));assert.equal(e.selection.candidate,item.candidate);assert.equal(e.policy.revision,item.controller);assert.deepEqual(e.origin,item.origin);assert.equal(e.apxTest.version,'0.3.0');assert.equal(e.cleanup,true);assert.equal(e.databaseMatch,true);assert.equal(e.freshness,true);assert.deepEqual(e.results.e5.counts,{tests:6,failures:0,errors:0,disabled:0});assert.equal(e.results.e6.counts.tests,10);assert.equal(e.results.e6.counts.errors,0);assert.equal(e.results.e6.counts.disabled,0);return e;}
try{
 if(mode==='behavior'){
  for(const [role,item] of Object.entries({red:manifest.red,green:manifest.green})){
   const source=checkout(item,role),e=checkArtifact(item),r=verify(item,source);
   if(role==='red'){
    assert.equal(e.exitStatus,1);assert.equal(e.results.e6.counts.failures,1);assert.equal(e.results.e6.executed.filter(x=>x.failed).length,1);assert.match(e.results.e6.executed.find(x=>x.failed).class,/test_apx_process/);
    assert.equal(r.status,1,r.stdout+r.stderr);assert.match(r.stdout,/Native execution failed/);assert(!r.stdout.includes('Authenticity:'),r.stdout+r.stderr);
   }else{assert.equal(e.exitStatus,0);assert.equal(e.results.e6.counts.failures,0);assert.equal(r.status,0,r.stdout+r.stderr);assert.match(r.stdout,/authenticated GitHub-hosted workflow evidence/);}
   const hosted=JSON.parse(c.exec('gh',['api',`repos/${manifest.repository}/actions/runs/${item.origin.run}`]));assert.equal(hosted.conclusion,role==='red'?'failure':'success');assert.equal(hosted.head_sha,item.head);
   const prStatuses=JSON.parse(c.exec('gh',['api',`repos/${manifest.repository}/commits/${item.head}/status`]));assert(prStatuses.statuses.some(x=>x.context==='Testing'&&x.state===(role==='red'?'failure':'success')&&x.target_url.endsWith('/'+item.origin.run)),'Actual '+role+' PR Testing status');
   records.push({role,run:item.origin.run,candidate:item.candidate,cliStatus:r.status,decision:r.stdout.trim(),nativeCounts:{e5:e.results.e5.counts,e6:e.results.e6.counts}});
  }
 }else if(mode==='stale'){
  const item=manifest.green,source=checkout(item,'stale'),before=fs.readFileSync(full(item.evidence)),e=checkArtifact(item),prefix='src/database/e24_owner/apex_apps/e24-qualify/';
  c.git(source,'config','user.email','qualification@example.invalid');c.git(source,'config','user.name','E24 real-evidence challenge');
  const file=rel=>path.join(source,prefix+rel),page='pages/p00001-home.apx';
  const cases=[
   ['embedded page code',()=>{const p=file(page);fs.writeFileSync(p,fs.readFileSync(p,'utf8').replace('secure_greetings.submit_request','secure_greetings.changed_request'));}],
   ['captured page addition',()=>fs.copyFileSync(path.join(root,'progress/E.24/validation-source/qualification/selection-inputs/new-page.apx'),file('pages/p00010-fidelity-addition.apx'))],
   ['page deletion',()=>fs.unlinkSync(file(page))],
   ['page rename',()=>fs.renameSync(file(page),file('pages/p00001-renamed-home.apx'))],
   ['shared application',()=>{const p=file('application.apx');fs.writeFileSync(p,fs.readFileSync(p,'utf8').replace('APP_NAME','APP_NAME_STALE'));}],
   ['binary asset',()=>{const p=file('shared-components/static-files/icons/app-icon-32.png'),b=fs.readFileSync(p);b[b.length-1]^=1;fs.writeFileSync(p,b);}],
   ['MMD metadata',()=>{const p=file('.apex/apexlang.json'),v=read(p);v.staleEvidenceChallenge=true;fs.writeFileSync(p,JSON.stringify(v)+'\n');}]
  ];
  for(const [name,mutate]of cases){
   c.git(source,'reset','--hard',item.candidate);c.git(source,'clean','-fd');mutate();
   const dirty=verify(item,source,false);assert.equal(dirty.status,1,'Dirty relevant mutation refused: '+name);
   c.git(source,'add','.');c.git(source,'commit','-m','test: '+name);
   const selection=cli(['run','--base',item.candidate,'--explain'],source,item);assert.equal(selection.status,0,selection.stderr);const sel=JSON.parse(selection.stdout);assert.deepEqual(sel.suites,['e5','e6']);assert.equal(sel.dirty.length,0);
   const stale=verify(item,source,false);assert.equal(stale.status,1,stale.stdout+stale.stderr);assert.match(stale.stdout,/Relevant input paths\/modes\/contents changed/);records.push({case:name,selected:sel.suites,status:stale.status,decision:stale.stdout.trim()});
  }
  c.git(source,'reset','--hard',item.candidate);c.git(source,'clean','-fd');fs.appendFileSync(path.join(source,'README.md'),'\nE24 documentation-only qualification.\n');c.git(source,'add','.');c.git(source,'commit','-m','docs: unrelated change');
  const selection=cli(['run','--base',item.candidate,'--explain'],source,item);assert.equal(selection.status,0,selection.stderr);assert.deepEqual(JSON.parse(selection.stdout).suites,[]);const reused=verify(item,source,false);assert.equal(reused.status,0,reused.stdout+reused.stderr);assert.deepEqual(fs.readFileSync(full(item.evidence)),before);const after=read(full(item.evidence));assert.equal(after.runId,e.runId);assert.equal(after.started,e.started);records.push({case:'README-only permitted local reuse',selected:[],status:reused.status,originalRunId:e.runId,originalStarted:e.started,evidenceUnchanged:true,decision:reused.stdout.trim()});
 }else if(mode==='native'){
  const item=manifest.green,source=checkout(item,'native'),e=checkArtifact(item),dir=path.dirname(full(item.nativeRecord)),record=read(full(item.nativeRecord));
  assert.equal(record.candidate,item.candidate);assert.equal(record.nativeCommit,e.environment.nativeProjectCommit);assert.equal(c.git(source,'rev-parse',record.nativeCommit+'^').trim(),item.candidate,'Native generated release directly descends from the tested candidate');assert.equal(c.git(source,'diff','--name-only',item.candidate,record.nativeCommit,'--','src'),'','Native lifecycle must preserve committed candidate source');assert.equal(record.sqlcl,'SQLcl: Release 26.3.2.0 Production Build: 26.3.2.330.1443');
  const baseline=read(path.join(dir,'source-baseline.json')),apex=read(path.join(dir,'apex-match.json'));assert.equal(baseline.source,item.candidate);assert.equal(baseline.method,'independent committed-source authoring before native deployment');assert.deepEqual(baseline.inputs,c.committedSnapshot(c.context(source,item.controller),['e5','e6'],item.candidate));assert.equal(apex.source,item.candidate);assert.equal(apex.allNativeFilesMatch,true);assert.equal(apex.files.length,23);
  for(const r of Object.values(e.results)){assert.equal(r.expectedDefinition,baseline.sha256);assert.equal(r.definitionBefore,baseline.sha256);assert.equal(r.definitionAfter,baseline.sha256);assert.equal(r.archiveSha256,record.archiveSha256);assert.equal(r.baseline.sha256,c.hash(fs.readFileSync(path.join(dir,'source-baseline.json'))));assert.equal(r.baseline.apexSha256,c.hash(fs.readFileSync(path.join(dir,'apex-match.json'))));}
  const zip=full(record.archive);assert.equal(c.hash(fs.readFileSync(zip)),record.archiveSha256);const members=c.exec('unzip',['-Z1',zip]).trim().split('\n').filter(x=>!x.endsWith('/')).sort();
  const expected=c.git(source,'ls-tree','-r','--name-only',record.nativeCommit,'--','dist').trim().split('\n').map(x=>x.slice(5)).sort();assert.deepEqual(members,expected,'Every native archive member matches generated committed distribution');
  for(const member of members){const actual=execFileSync('unzip',['-p',zip,member],{maxBuffer:32*1024*1024});const committed=execFileSync('git',['-C',source,'show',record.nativeCommit+':dist/'+member],{maxBuffer:32*1024*1024});assert.equal(c.hash(actual),c.hash(committed),member);}
  const retention=read(full(manifest.retention));assert.equal(retention.archiveSha256,record.archiveSha256);assert.equal(retention.candidate,item.candidate);assert.equal(retention.requestPairs,20);assert.equal(retention.fieldsPreserved,true);assert.equal(retention.nativeRepeat,true);assert.equal(retention.nativeCaptureFiles,23);assert.equal(retention.captureMatches,true);
  const requiredReceipts={seed:'PASS exact target identity, valid definitions and all fields of twenty retained request/audit pairs',deploy:'Import successful.',repeat:'PASS exact target identity, valid definitions and all fields of twenty retained request/audit pairs',identity:'PASS owned isolated E24_TARGET/E24CLIPDB',capture:'APEX_APPLICATION',match:'PASS E24 native prepared apex-match'};
  for(const [name,marker]of Object.entries(requiredReceipts)){const receipt=retention.receipts[name];assert(receipt,'Missing actual retention receipt '+name);const data=fs.readFileSync(full(receipt.path));assert.equal(c.hash(data),receipt.sha256,name+' receipt changed');assert(data.toString().includes(marker),name+' observed outcome missing');}
  const localDefinition=read(full(retention.definitionRecord));assert.equal(localDefinition.candidate,item.candidate);assert.deepEqual(localDefinition.identity,['E24_TARGET','E24CLIPDB']);assert.equal(localDefinition.actual,baseline.sha256);assert.equal(localDefinition.expected,baseline.sha256);assert.equal(localDefinition.definitionMatches,true);assert.equal(localDefinition.exactRetainedRowsMatch,true);assert.deepEqual(localDefinition.retainedRows,Array.from({length:20},(_,i)=>{const key='E24-RETAIN-'+String(i+1).padStart(2,'0');return ['PL',key,'Retained greeting '+(i+1),'E24_USER','PL',key,'E24_USER'];}),'Exact retained keys and every request/audit field');
  const localCapture=read(full(retention.captureRecord));assert.equal(localCapture.source,item.candidate);assert.equal(localCapture.allNativeFilesMatch,true);assert.deepEqual(localCapture.files,apex.files,'Local repeated native capture matches the hosted/candidate file set');
  for(const name of ['stage.log','verify.log','release.log','package.log','deploy.log','capture.log'])assert(fs.statSync(path.join(dir,name)).size>0,name);
  assert.match(fs.readFileSync(path.join(dir,'verify.log'),'utf8'),/Errors:\s+0/);assert.match(fs.readFileSync(path.join(dir,'deploy.log'),'utf8'),/Import successful/);assert.match(fs.readFileSync(path.join(dir,'platform-cleanup.txt'),'utf8'),/removed/);
  records.push({candidate:item.candidate,nativeCommit:record.nativeCommit,archiveMembers:members.length,allMemberHashesMatch:true,nativeFiles:23,independentDefinitionsMatch:true,retainedPairs:20,cleanup:true});
 }else throw Error('Expected behavior, stale or native');
 console.log(JSON.stringify({mode,source:manifest.green.candidate,checks:records},null,2));
}finally{fs.rmSync(temp,{recursive:true,force:true});}
