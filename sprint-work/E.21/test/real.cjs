'use strict';
// Actual Oracle acceptance exercise. Synthetic verifier cases live in core.test.cjs.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),{spawnSync,spawn}=require('node:child_process'),c=require('../lib/core.cjs');
async function main(){
 const source=process.env.APXTEST_FIXTURE_REPO;if(!source)throw Error('Set APXTEST_FIXTURE_REPO to the current dedicated E.21 repository');
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'e21-candidate-')),out=path.resolve(process.env.APXTEST_MATRIX_OUT||path.join(os.tmpdir(),'e21-matrix-'+Date.now()));fs.mkdirSync(out,{recursive:true});
 c.exec('git',['clone','--quiet',source,root]);c.git(root,'config','user.email','e21@example.invalid');c.git(root,'config','user.name','E21 acceptance');
 const revision=c.git(root,'rev-parse','HEAD').trim(),cli=path.resolve(__dirname,'../bin/apxTest.cjs'),env={...process.env,APXTEST_ROOT:root,APXTEST_POLICY_COMMIT:revision};
 const receipts=[];
 function invoke(name,args,expected=0){const r=spawnSync(process.execPath,[cli,...args],{env,encoding:'utf8',timeout:180000,maxBuffer:16*1024*1024});fs.writeFileSync(path.join(out,name+'.log'),r.stdout+r.stderr);if(r.status!==expected)throw Error(name+': unexpected exit '+r.status+'\n'+r.stdout+r.stderr);receipts.push({name,command:['apxTest',...args],exit:r.status});return r.stdout;}
 const commit=message=>{c.git(root,'add','.');c.git(root,'commit','-m',message);};
 function run(name,args=[],expected=0){invoke(name,['run',...args,'--out',path.join(out,name)],expected);return path.join(out,name,'evidence.json');}
 function verify(name,file,expected=0,required){return invoke(name,['verify','--evidence',file,...(required?['--required',required]:[])],expected);}
 const base=revision;
 fs.appendFileSync(path.join(root,'fixtures/e5/api.sql'),'\n-- E.21 selective source change\n');commit('feat: E5-only candidate');
 const exp=JSON.parse(invoke('e5-explain',['run','--base',base,'--explain']));if(!c.equal(exp.suites,['e5']))throw Error('E5 selection mismatch');
 const e5=run('e5-selective',['--base',base]);verify('e5-verify',e5,0,'e5');
 c.git(root,'switch','--detach',base);fs.appendFileSync(path.join(root,'fixtures/e6/api.sql'),'\n-- E.21 selective source change\n');commit('feat: E6-only candidate');
 const exp6=JSON.parse(invoke('e6-explain',['run','--base',base,'--explain']));if(!c.equal(exp6.suites,['e6']))throw Error('E6 selection mismatch');
 const e6=run('e6-selective',['--base',base]);verify('e6-verify',e6,0,'e6');
 c.git(root,'switch','--detach',base);
 const bulk=run('bulk',['--all']);verify('bulk-verify',bulk);
 fs.writeFileSync(path.join(root,'README.md'),'Unrelated documentation after testing\n');commit('docs: unrelated change');verify('readme-reuse',bulk);
 for(const f of ['fixtures/e6/api.sql','fixtures/e6/contract.sql','fixtures/e6/schema.sql','fixtures/e6/tests.sql','fixtures/e6/fault.sql','lib/oracle.cjs','platform/application.sql','toolchain.json']){
  const p=path.join(root,f),before=fs.readFileSync(p);fs.appendFileSync(p,'\n-- changed relevant dependency\n');verify('stale-'+f.replaceAll('/','-'),bulk,1);fs.writeFileSync(p,before);
 }
 fs.writeFileSync(path.join(root,'fixtures/e6/new.sql'),'new relevant member');verify('new-scoped-file',bulk,1);fs.unlinkSync(path.join(root,'fixtures/e6/new.sql'));
 const api6=path.join(root,'fixtures/e6/api.sql'),save6=fs.readFileSync(api6);fs.unlinkSync(api6);verify('deleted-scoped-file',bulk,1);fs.writeFileSync(api6,save6);
 const report=path.join(out,'bulk/e5-junit.xml'),xml=fs.readFileSync(report);fs.appendFileSync(report,'tampered');verify('tampered-native-report',bulk,1);fs.writeFileSync(report,xml);
 const packageOnly=run('package-only',['--suite','E6_TEST.TEST_SECURE_GREETINGS']);verify('package-incomplete',packageOnly,1,'e6');
 const partial=run('single-test',['--test','E6_TEST.TEST_SECURE_GREETINGS.creates_pair']);verify('single-incomplete',partial,1,'e6');
 for(const [suite,file,from,to]of [['e5','fixtures/e5/api.sql','values (trim(p_text), p_active)','values (p_text, p_active)'],['e6','fixtures/e6/contract.sql',"return 'Hello '||trim(p_text)||p_suffix;","return 'Broken '||trim(p_text)||p_suffix;"]]){
  const p=path.join(root,file),original=fs.readFileSync(p,'utf8');if(!original.includes(from))throw Error('Mutation not applied');fs.writeFileSync(p,original.replace(from,to));commit('test: '+suite+' real assertion failure');
  const evidence=run(suite+'-assertion-failure',['--suite',suite==='e5'?'E5_TEST:e5.entries':'E6_TEST:e6.requests'],1);verify(suite+'-failure-rejected',evidence,1,suite);
  fs.writeFileSync(p,original);commit('fix: '+suite+' correction');const fixed=run(suite+'-recovery',['--suite',suite==='e5'?'E5_TEST:e5.entries':'E6_TEST:e6.requests']);verify(suite+'-recovery-verified',fixed,0,suite);
 }
 // Native missing/disabled inventory must be refused, independently of SQL process success.
 const testsFile=path.join(root,'fixtures/e5/tests.sql'),testSource=fs.readFileSync(testsFile,'utf8');
 fs.writeFileSync(testsFile,testSource.replace('--%test(Trims valid text)','--%test(Trims valid text)\n  --%disabled'));
 commit('test: disable mandatory native test');const disabled=run('disabled-native',['--suite','E5_TEST:e5.entries'],1);verify('disabled-refused',disabled,1,'e5');
 fs.writeFileSync(testsFile,testSource);commit('fix: enable native test');
 const extra=path.join(root,'fixtures/e5/preservation-tests.sql'),extraSource=fs.readFileSync(extra,'utf8');fs.writeFileSync(extra,extraSource.replace('--%suite(Rejected operations preserve existing rows)','-- removed suite annotation for inventory refusal trial'));commit('test: remove native package from discovery');const missing=run('missing-native-package',['--suite','E5_TEST:e5.entries']);verify('missing-package-refused',missing,1,'e5');fs.writeFileSync(extra,extraSource);commit('fix: restore native package');
 // Deliberately invalidate only the disposable user's random password after native tests.
 // This causes a real cleanup login failure; no password is exposed or retained.
 const sabotage=testSource.replace('  --%test(Trims valid text)',"  --%afterall\n  procedure cleanup_challenge;\n\n  --%test(Trims valid text)").replace('  procedure trims_text is',"  procedure cleanup_challenge is p varchar2(80):='Aa1_'||dbms_random.string('x',32);begin execute immediate 'alter user '||user||' identified by \"'||p||'\"';end;\n  procedure trims_text is");
 fs.writeFileSync(testsFile,sabotage);commit('test: real cleanup failure challenge');const failedCleanup=run('cleanup-failure',['--suite','E5_TEST:e5.entries'],1);verify('cleanup-refused',failedCleanup,1,'e5');
 const dirtyEvidence=c.read(failedCleanup);if(dirtyEvidence.cleanup!==false)throw Error('Cleanup challenge did not produce actual cleanup failure');
 const {admin}=require('../lib/oracle.cjs'),db=require('oracledb'),crypto=require('node:crypto');
 for(const schema of dirtyEvidence.environment.schemas){if(!/^E21_[A-F0-9]{10}E5$/.test(schema))throw Error('Unsafe recovery scope');const password='Aa1_'+crypto.randomBytes(20).toString('hex');admin('alter user '+schema+' identified by "'+password+'";');const con=await db.getConnection({user:schema,password,connectString:env.APXTEST_CONNECT||'127.0.0.1:1521/FREEPDB1'});try{await con.execute("begin apex_util.set_security_group_id(apex_util.find_security_group_id('E21_APP'));for r in (select apex_session_id from apex_workspace_sessions where user_name=user) loop apex_session.delete_session(r.apex_session_id);end loop;end;");await con.commit();}finally{await con.close();}const recovered=admin("begin apex_instance_admin.remove_schema(p_workspace=>'E21_APP',p_schema=>'"+schema+"');end;\n/\ndrop user "+schema+" cascade;\nselect 'REMAINING:'||count(*) from dba_users where username='"+schema+"';");fs.writeFileSync(path.join(out,'cleanup-recovered.log'),recovered);if(!recovered.includes('REMAINING:0'))throw Error('Scoped cleanup recovery failed');}
 fs.writeFileSync(testsFile,testSource);commit('fix: restore cleanup behavior');
 const contextTests=path.join(root,'fixtures/e6/tests.sql'),contextSource=fs.readFileSync(contextTests,'utf8');
 const definitionChallenge=contextSource.replace(' --%test(Creates one expected request and audit pair)'," --%afterall\n procedure changes_definition;\n\n --%test(Creates one expected request and audit pair)").replace(' procedure setup is'," procedure changes_definition is begin execute immediate 'create table unexplained_change(id number)';end;\n procedure setup is");
 fs.writeFileSync(contextTests,definitionChallenge);commit('test: unexplained database definition change');const changedDB=run('database-definition-change',['--suite','E6_TEST:e6.requests'],1);verify('database-change-refused',changedDB,1,'e6');if(c.read(changedDB).databaseMatch!==false)throw Error('Database change not detected');fs.writeFileSync(contextTests,contextSource);commit('fix: restore database test behavior');
 // Modify an already committed runner input during actual asynchronous native execution.
 const raceOut=path.join(out,'input-race'),p=spawn(process.execPath,[cli,'run','--all','--out',raceOut],{env});let output='';p.stdout.on('data',x=>output+=x);p.stderr.on('data',x=>output+=x);
 const race=path.join(root,'lib/core.cjs'),before=fs.readFileSync(race);await new Promise(r=>setTimeout(r,1500));fs.appendFileSync(race,'\n// relevant modification during actual execution\n');const code=await new Promise(r=>p.on('close',r));fs.writeFileSync(path.join(out,'input-race.log'),output);fs.writeFileSync(race,before);if(code!==1||c.read(path.join(raceOut,'evidence.json')).freshness!==false)throw Error('Actual input race was not refused');verify('race-verify',path.join(raceOut,'evidence.json'),1);
 fs.writeFileSync(path.join(out,'matrix.json'),JSON.stringify({kind:'real Oracle CLI execution',source:revision,receipts,root,tests:Object.fromEntries(Object.entries(c.read(bulk).results).map(([s,r])=>[s,r.executed.length])),finished:new Date().toISOString()},null,2)+'\n');console.log('PASS actual E5/E6 selective, bulk, mutations/recovery, dependency staleness and input race; '+out);
}
main().catch(e=>{console.error(e.message);process.exitCode=1;});
