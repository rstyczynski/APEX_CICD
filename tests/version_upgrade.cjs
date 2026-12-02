'use strict';
// Actual native runs from two immutable tool versions; no reconstructed reports.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),assert=require('node:assert/strict'),{execFileSync,spawnSync}=require('node:child_process'),crypto=require('node:crypto');
const root=path.resolve(__dirname,'..'),repo=process.env.E22_TOOL_REPO||path.join(root,'.local-apex/e22-repo'),out=path.join(root,'progress/E.22/tests','upgrade-'+new Date().toISOString().replaceAll(/[:.]/g,'-'));fs.mkdirSync(out,{recursive:true});
const git=(...args)=>execFileSync('git',['-C',repo,...args],{encoding:'utf8'}).trim();
const revisions={ '0.2.0':'7413054','0.2.1':'b9aa266'},candidate=git('rev-parse','b9aa266'),saved=[];
const td=fs.mkdtempSync(path.join(os.tmpdir(),'e22-version-tools-'));
try{
 const candidateRoot=path.join(td,'candidate');execFileSync('git',['clone','--quiet',repo,candidateRoot]);execFileSync('git',['-C',candidateRoot,'checkout','--quiet',candidate]);
 for(const [version,ref]of Object.entries(revisions)){
  const revision=git('rev-parse',ref),tool=path.join(td,version);fs.mkdirSync(tool);const archive=execFileSync('git',['-C',repo,'archive',revision]);execFileSync('tar',['-x','-C',tool],{input:archive});fs.symlinkSync(path.join(root,'sprint-work/E.22/node_modules'),path.join(tool,'node_modules'),'dir');
  const dir=path.join(out,version),env={...process.env,APXTEST_ROOT:candidateRoot,APXTEST_POLICY_COMMIT:candidate,APXTEST_VERSION:'99.0.0',APXTEST_ADMIN_COMMAND:process.env.APXTEST_ADMIN_COMMAND||'["podman","--connection","apex-cicd","exec","-i","--user","oracle","apex-db","bash","-lc","sqlplus -s / as sysdba"]'};
  const r=spawnSync(process.execPath,[path.join(tool,'bin/apxTest.cjs'),'run','--all','--out',dir],{env,encoding:'utf8',timeout:240000,maxBuffer:16000000});fs.writeFileSync(path.join(out,version+'.log'),r.stdout+r.stderr);assert.equal(r.status,0,r.stdout+r.stderr);
  const file=path.join(dir,'evidence.json'),bytes=fs.readFileSync(file),e=JSON.parse(bytes),digest=crypto.createHash('sha256').update(execFileSync('git',['-C',repo,'show',revision+':package.json'])).digest('hex');
  assert.equal(e.tools.apxTest,version);assert.equal(e.apxTest.version,version);assert.equal(e.apxTest.manifestSha256,digest);assert(e.cleanup&&e.databaseMatch&&e.freshness);assert.deepEqual(e.runner,e.runnerAfter);assert.equal(e.selection.candidate,candidate);assert.equal(Object.values(e.results).reduce((n,x)=>n+x.counts.tests,0),15);
  const v=spawnSync(process.execPath,[path.join(tool,'bin/apxTest.cjs'),'verify','--evidence',file],{env,encoding:'utf8'});assert.equal(v.status,0,v.stdout+v.stderr);fs.writeFileSync(path.join(out,version+'-verify.log'),v.stdout+v.stderr);
  saved.push({version,revision,candidate,evidence:file,bytesSha256:crypto.createHash('sha256').update(bytes).digest('hex'),manifestSha256:digest});
 }
 for(const s of saved)assert.equal(crypto.createHash('sha256').update(fs.readFileSync(s.evidence)).digest('hex'),s.bytesSha256,'upgrade changed prior evidence');assert.notEqual(saved[0].manifestSha256,saved[1].manifestSha256);
 fs.writeFileSync(path.join(out,'receipt.json'),JSON.stringify({kind:'two actual immutable executing tools, same committed Oracle candidate',candidate,runs:saved,oldEvidenceUnchanged:true,pass:true},null,2)+'\n');fs.writeFileSync(path.join(root,'progress/E.22/tests/upgrade-latest.txt'),path.relative(root,out)+'\n');console.log('PASS two real apxTest versions,30 native assertions, stable retained bytes, source and cleanup; '+out);
}finally{fs.rmSync(td,{recursive:true,force:true});}
