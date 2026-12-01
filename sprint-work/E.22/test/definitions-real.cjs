'use strict';
// Real Oracle DDL challenges, not synthetic reports or a schema deployment engine.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),crypto=require('node:crypto'),assert=require('node:assert/strict'),db=require('oracledb');
const core=require('../lib/core.cjs'),{admin,executeSources}=require('../lib/oracle.cjs'),{productionDigest,definitions,definitionHash}=require('../lib/definitions.cjs');
async function main(){
 const root=process.env.APXTEST_ROOT||path.resolve(__dirname,'..'),ctx=core.context(root),sel=core.selection(ctx,{all:true});if(sel.dirty.length)throw Error('Committed challenge source required');
 const hosted=!process.env.APXTEST_DRIFT_LOCAL,out=path.resolve(process.env.APXTEST_DRIFT_OUT||'result/definition-challenges');fs.mkdirSync(out,{recursive:true});
 const privateFile=path.join(os.tmpdir(),'e21-drift-'+crypto.randomUUID()+'.json'),made=[],connections=[],receipts=[];
 let prepared;
 try{
 if(hosted)prepared=core.read(path.join(process.env.RUNNER_TEMP,'prepared-fresh.json'));
 else {
  const pw='Aa1_'+crypto.randomBytes(20).toString('hex'),suffix=crypto.randomBytes(4).toString('hex').toUpperCase(),suites={};
  for(const suite of ['e5','e6']){
   const pair=[];
   for(const role of ['B','T']){
    const schema='E21_D'+suffix+role+suite.toUpperCase();made.push(schema);
    admin(`create user ${schema} identified by "${pw}" quota 30m on users;\ngrant create session,create table,create procedure,create trigger,create view,create synonym,create sequence to ${schema};`);
    const c=await db.getConnection({user:schema,password:pw,connectString:process.env.APXTEST_CONNECT||'127.0.0.1:1521/FREEPDB1'});connections.push(c);
    const cfg=ctx.policy.suites[suite];await executeSources(c,ctx.root,cfg.install.filter(f=>!cfg.testFiles.includes(f)));pair.push(c);
   }
   const baseline=await definitions(pair[0]),expected=definitionHash(baseline);assert.equal(await productionDigest(pair[1]),expected,'separate native source installations must match');
   fs.writeFileSync(path.join(out,suite+'-independent-baseline.json'),JSON.stringify({source:sel.candidate,definition:baseline,sha256:expected},null,2)+'\n');
   suites[suite]={schema:made[made.length-1],password:pw,connect:process.env.APXTEST_CONNECT||'127.0.0.1:1521/FREEPDB1',archiveSha256:'local direct committed-source install',expectedDefinition:expected};
  }
  prepared={source:sel.candidate,build:'25.4.1.022.0618',method:'SQLcl PROJECT packaged migrations',framework:'E5_UT',baseline:{method:'independent committed-source authoring before native deployment',source:sel.candidate},suites};
 }
 fs.writeFileSync(privateFile,JSON.stringify(prepared),{mode:0o600});
 const trials=[
  ['e5','check',"alter table hello_entries disable constraint hello_text_valid","alter table hello_entries enable constraint hello_text_valid"],
  ['e5','check-expression',["alter table hello_entries drop constraint hello_text_valid","alter table hello_entries add constraint hello_text_valid check(length(trim(entry_text)) between 1 and 99)"],["alter table hello_entries drop constraint hello_text_valid","alter table hello_entries add constraint hello_text_valid check(length(trim(entry_text)) between 1 and 100)"]],
  ['e5','default',"alter table hello_entries modify active default 'N'","alter table hello_entries modify active default 'Y'"],
  ['e5','grant',"grant select on hello_entries to public","revoke select on hello_entries from public"],
  ['e5','column-grant',"grant update(entry_text) on hello_entries to public","revoke update on hello_entries from public"],
  ['e5','index',"create index drift_index on hello_entries(entry_text)","drop index drift_index"],
  ['e5','trigger',"create or replace trigger drift_trigger before insert on hello_entries begin null;end;","drop trigger drift_trigger"],
  ['e6','default',"alter table country_permissions modify enabled default 'N'","alter table country_permissions modify enabled default 'Y'"],
  ['e6','grant',"grant select on greeting_requests to public","revoke select on greeting_requests from public"],
 ];
 for(const [suite,type,sql,restore]of trials){await trial(suite,type,sql,restore);}
 for(const suite of ['e5','e6']){
  const p=prepared.suites[suite],c=await db.getConnection({user:p.schema,password:p.password,connectString:p.connect});connections.push(c);
  const rows=(await c.execute("select constraint_name,table_name,constraint_type from user_constraints where constraint_type in ('P','R') or (constraint_type='C' and upper(search_condition_vc) not like '%IS NOT NULL%') order by table_name,constraint_type")).rows;
  // Every E.5/E.6 primary and foreign key is challenged; restoration uses its actual native name.
  for(const [name,table,type]of rows){if(!/^[A-Z0-9_]+$/.test(name+table))throw Error('Unsafe constraint identifier');await trial(suite,type+'-'+table,`alter table ${table} disable constraint ${name} cascade`,`alter table ${table} enable constraint ${name}`);}
  // Disabling a referenced PK CASCADE disables the FK too; restore every key after each trial below.
 }
 async function trial(suite,name,sql,restore){
  const p=prepared.suites[suite],c=await db.getConnection({user:p.schema,password:p.password,connectString:p.connect});
  try{
   const expected=p.expectedDefinition;
   fs.writeFileSync(path.join(out,suite+'-observed-target.json'),JSON.stringify(await definitions(c),null,2)+'\n');
   assert.equal(await productionDigest(c),expected,'clean/restored target mismatch '+suite+' '+name);
   const shape=JSON.stringify((await c.execute("select name,type,line,text from user_source where type in ('PACKAGE','PACKAGE BODY') order by name,type,line")).rows)+JSON.stringify((await c.execute('select table_name,column_name,data_type,data_length from user_tab_columns order by table_name,column_id')).rows);
   for(const statement of [sql].flat())await c.execute(statement);
   try{
    assert.notEqual(await productionDigest(c),expected,'drift escaped native metadata '+name);
    assert.equal(JSON.stringify((await c.execute("select name,type,line,text from user_source where type in ('PACKAGE','PACKAGE BODY') order by name,type,line")).rows)+JSON.stringify((await c.execute('select table_name,column_name,data_type,data_length from user_tab_columns order by table_name,column_id')).rows),shape,'challenge changed package bodies or column names/types');
    const target=path.join(out,suite+'-'+name);fs.mkdirSync(target,{recursive:true});
    const previous=process.env.APXTEST_PREPARED_JSON;process.env.APXTEST_PREPARED_JSON=privateFile;
    let result;try{result=await require('../lib/prepared.cjs').runPrepared(ctx,{candidate:sel.candidate,suites:[suite]},target);}finally{if(previous===undefined)delete process.env.APXTEST_PREPARED_JSON;else process.env.APXTEST_PREPARED_JSON=previous;}
    assert.equal(result.exitStatus,1);assert.equal(result.databaseMatch,false);assert.equal(result.cleanup,true);assert.match(fs.readFileSync(path.join(target,'execution.log'),'utf8'),/mismatch independent committed-source baseline/);
    receipts.push({suite,name,expected,rejected:true,unchangedPackagesAndColumnTypes:true});
   }finally{
    for(const statement of [restore].flat())await c.execute(statement);
    const disabled=(await c.execute("select table_name,constraint_name from user_constraints where status='DISABLED' and constraint_type='R'")).rows;
    for(const [table,key]of disabled)await c.execute(`alter table "${table}" enable constraint "${key}"`);
   }
   assert.equal(await productionDigest(c),expected,'restoration mismatch '+name);
   console.log('PASS '+suite+' '+name+': independent baseline refusal and restoration; package bodies/column types unchanged');
  }finally{await c.close();}
 }
 fs.writeFileSync(path.join(out,'receipt.json'),JSON.stringify({source:sel.candidate,kind:hosted?'real packaged-target Oracle DDL challenges':'real independently installed Oracle source/target DDL challenges',receipts,finished:new Date().toISOString()},null,2)+'\n');
 }finally{for(const c of connections)await c.close();for(const schema of made.reverse())admin(`drop user ${schema} cascade;`);if(fs.existsSync(privateFile))fs.unlinkSync(privateFile);}
}
main().catch(e=>{console.error(e.message);process.exitCode=1;});
