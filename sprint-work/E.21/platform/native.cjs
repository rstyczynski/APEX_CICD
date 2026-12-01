'use strict';
// One native qualification fixture operation per named Actions step.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),db=require('oracledb');
const core=require('../lib/core.cjs'),{hash,git}=core,{admin,executeSources}=require('../lib/oracle.cjs'),{productionDigest,definitions,definitionHash}=require('../lib/definitions.cjs');
const mode=process.argv[2],tmp=process.env.RUNNER_TEMP,root=process.env.APXTEST_ROOT||path.resolve(__dirname,'..'),file=path.join(tmp,'native-private.json'),schemas={e5:'E21_E5',e6:'E21_E6'};
async function create(pw){for(const schema of Object.values(schemas)){
 const result=admin(`create user ${schema} identified by "${pw}" quota 100m on users;\ngrant create session,create table,create procedure,create view,create trigger,create synonym,create sequence to ${schema};\nbegin apex_instance_admin.add_schema(p_workspace=>'E21_APP',p_schema=>'${schema}');end;\n/\nbegin for r in (select object_name from dba_objects where owner='UT3' and object_type in ('PACKAGE','TYPE') and status='VALID') loop execute immediate 'grant execute on UT3.'||r.object_name||' to ${schema}';end loop;end;\n/`);if(/^\s*(ORA-|PLS-|SP2-)/m.test(result))throw Error(result);
}}
async function main(){
 if(mode==='schemas'){const pw='Aa1_'+crypto.randomBytes(20).toString('hex');console.log('::add-mask::'+pw);await create(pw);fs.writeFileSync(file,JSON.stringify({password:pw}),{mode:0o600});fs.appendFileSync(process.env.GITHUB_ENV,'NATIVE_PASSWORD='+pw+'\n');return;}
 const data=JSON.parse(fs.readFileSync(file)),connect=async schema=>{const c=await db.getConnection({user:schema,password:data.password,connectString:'127.0.0.1:1521/FREEPDB1'});c.callTimeout=60000;return c;};
 if(mode==='author'){const cfg=JSON.parse(fs.readFileSync(path.join(root,'policy/apxtest.json')));for(const [suite,schema]of Object.entries(schemas)){const c=await connect(schema);try{const prod=cfg.suites[suite].install.filter(f=>!cfg.suites[suite].testFiles.includes(f));await executeSources(c,root,prod);await c.execute('create table preserved(id number primary key,message varchar2(80))');}finally{await c.close();}}}
 else if(mode==='reset'){for(const schema of Object.values(schemas)){const out=admin(`begin apex_instance_admin.remove_schema(p_workspace=>'E21_APP',p_schema=>'${schema}');end;\n/\ndrop user ${schema} cascade;`);if(/^\s*(ORA-|PLS-|SP2-)/m.test(out))throw Error(out);}await create(data.password);}
 else if(mode==='add-column'||mode==='restore-previous'){for(const schema of Object.values(schemas)){const c=await connect(schema);try{await c.execute('alter table preserved '+(mode==='add-column'?'add (extra varchar2(80))':'drop column extra'));}finally{await c.close();}}}
 else if(mode==='seed'){for(const schema of Object.values(schemas)){const c=await connect(schema);try{for(let i=1;i<=20;i++)await c.execute('insert into preserved(id,message) values (:id,:message)',{id:i,message:'retained synthetic row '+i});await c.commit();}finally{await c.close();}}}
 else if(mode==='assert-retained'){for(const schema of Object.values(schemas)){const c=await connect(schema);try{const r=await c.execute("select id,message from preserved order by id");if(r.rows.length!==20||r.rows.some(([id,m])=>m!=='retained synthetic row '+id))throw Error('Retained data changed');const cols=await c.execute("select count(*) from user_tab_columns where table_name='PRESERVED' and column_name='EXTRA'");if(cols.rows[0][0]!==1)throw Error('Native upgrade column absent');console.log(schema+': twenty complete retained rows and upgrade column verified');}finally{await c.close();}}}
 else if(mode==='baseline'){
  const phase=process.argv[3];if(!['fresh','upgrade'].includes(phase))throw Error('Invalid baseline phase');
  const ctx=core.context(root),sel=core.selection(ctx,{all:true});if(sel.dirty.length)throw Error('Baseline source is not committed');
  const target=path.resolve('result/source-baseline-'+phase+'.json');if(fs.existsSync(target))throw Error('Independent baseline already frozen');
  const suites={};for(const [suite,schema]of Object.entries(schemas)){
   // Materialize the committed source in a separate disposable reference schema.
   // Neither an authoring target nor a deployed target can define the expectation.
   const reference='E21_B'+crypto.randomBytes(5).toString('hex').toUpperCase()+suite.toUpperCase(),password='Aa1_'+crypto.randomBytes(20).toString('hex');let ref,c,made=false;
   if(process.env.GITHUB_ACTIONS==='true')console.log('::add-mask::'+password);
   try{
    admin(`create user ${reference} identified by "${password}" quota 100m on users;\ngrant create session,create table,create procedure,create view,create trigger,create synonym,create sequence to ${reference};`);made=true;
    ref=await db.getConnection({user:reference,password,connectString:'127.0.0.1:1521/FREEPDB1'});ref.callTimeout=60000;
    const cfg=ctx.policy.suites[suite];await executeSources(ref,ctx.root,cfg.install.filter(f=>!cfg.testFiles.includes(f)));
    await ref.execute('create table preserved(id number primary key,message varchar2(80))');
    if(phase==='upgrade')await ref.execute('alter table preserved add (extra varchar2(80))');
    const errors=(await ref.execute('select name,line,text from user_errors order by name,sequence')).rows;if(errors.length)throw Error('Independent reference compilation failed');
    const definition=await definitions(ref),sha256=definitionHash(definition);c=await connect(schema);
    const authoredDefinition=await productionDigest(c);if(authoredDefinition!==sha256)throw Error('Native authored definitions differ from independent committed-source reference: '+suite);
    suites[suite]={sha256,definition,referenceConstruction:'Fresh separate Oracle schema from recorded candidate production fixture files and declared qualification table change',referenceSchema:reference,authoredDefinition};
   }catch(error){throw Error(error.message.replaceAll(password,'[REDACTED]'));}
   finally{if(c)await c.close();if(ref)await ref.close();if(made)admin(`drop user ${reference} cascade;`);}
  }
  fs.writeFileSync(target,JSON.stringify({method:'independent committed-source authoring before native deployment',source:sel.candidate,inputs:sel.inputs,sourceExportCommit:git(path.join(tmp,'native'),'rev-parse','HEAD').trim(),phase,suites},null,2)+'\n',{flag:'wx'});
 }
 else if(mode==='manifest'){
  const phase=process.argv[3],archive=process.argv[4],map={},baselineFile=path.resolve('result/source-baseline-'+(phase==='fresh'?'fresh':'upgrade')+'.json'),baseline=core.read(baselineFile);
  if(baseline.source!==git(root,'rev-parse','HEAD').trim()||!core.equal(baseline.inputs,core.committedSnapshot(core.context(root),Object.keys(schemas),baseline.source)))throw Error('Independent baseline/source mismatch');
  for(const [suite,schema]of Object.entries(schemas))map[suite]={schema,password:data.password,connect:'127.0.0.1:1521/FREEPDB1',archiveSha256:hash(fs.readFileSync(archive)),expectedDefinition:baseline.suites[suite].sha256};
  fs.writeFileSync(path.join(tmp,'prepared-'+phase+'.json'),JSON.stringify({baseline:{method:baseline.method,source:baseline.source,sourceExportCommit:baseline.sourceExportCommit,sha256:hash(fs.readFileSync(baselineFile))},method:'SQLcl PROJECT packaged migrations',nativeProjectCommit:git(path.join(tmp,'native'),'rev-parse','HEAD').trim(),phase,source:baseline.source,build:'25.4.1.022.0618',framework:'UT3',suites:map}),{mode:0o600});
 }
 else throw Error('Unknown fixture operation');
}
main().catch(e=>{console.error(e.message.replaceAll(process.env.NATIVE_PASSWORD||'__none__','[REDACTED]'));process.exitCode=1;});
