'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),db=require('oracledb');
const {exec,hash,report}=require('./core.cjs');
function admin(body){const argv=JSON.parse(process.env.APXTEST_ADMIN_COMMAND||'null');if(!Array.isArray(argv)||!argv.length)throw Error('Configure APXTEST_ADMIN_COMMAND as SQL client argv JSON');return exec(argv[0],argv.slice(1),{input:'whenever sqlerror exit failure rollback\nset echo off verify off define off feedback off heading off pagesize 0 linesize 32767\nalter session set container=FREEPDB1;\n'+body+'\nprompt APX_ADMIN_DONE\nexit\n'});}
function statements(sql){let buf='',block=false,out=[];for(const line of sql.split(/\r?\n/)){
 if(!buf.trim()&&(/^[ \t]*--/.test(line)||!line.trim()))continue;
 if(!buf.trim())block=/^\s*(create\s+or\s+replace\s+(package|trigger)|begin\b|declare\b)/i.test(line);
 if(line.trim()==='/'){if(buf.trim())out.push(buf.trim());buf='';block=false;continue;}
 buf+=line+'\n';if(!block&&/;\s*$/.test(line)){out.push(buf.trim().replace(/;\s*$/,''));buf='';}
 }if(buf.trim())throw Error('Incomplete fixture SQL');return out;}
async function executeSources(conn,root,list){for(const f of list){const p=path.join(root,f);if(fs.lstatSync(p).isSymbolicLink())throw Error('SQL fixture symlink refused');for(const sql of statements(fs.readFileSync(p,'utf8')))try{await conn.execute(sql);}catch(e){throw Error(f+' ['+sql.slice(0,90)+']: '+e.message);}}}
async function runNative(ctx,selection,out){
 if(process.env.APXTEST_PREPARED_JSON)return require("./prepared.cjs").runPrepared(ctx,selection,out);
 const suffix=crypto.randomBytes(5).toString('hex').toUpperCase(),pw='Aa1_'+crypto.randomBytes(20).toString('hex'),framework=process.env.APXTEST_UT_OWNER||'E5_UT';
 if(!/^[A-Z][A-Z0-9_]*$/.test(framework))throw Error('Invalid framework owner');
 const made=[],results={},log=[],environment={connect:process.env.APXTEST_CONNECT||'127.0.0.1:1521/FREEPDB1',pdb:'FREEPDB1',application:812103,schemas:[]};let stage='bootstrap',cleanup=true,databaseMatch=true,status=0,tools={node:process.version,oracledb:db.versionString};
 try{
 for(const suite of selection.suites){const cfg=ctx.policy.suites[suite],schema='E21_'+suffix+suite.toUpperCase();
  if(!/^[A-Z][A-Z0-9_]{1,29}$/.test(schema))throw Error('Invalid isolated schema');
  made.push(schema);environment.schemas.push(schema);
  const output=admin(`create user ${schema} identified by "${pw}" quota 30m on users;\ngrant create session,create table,create procedure,create trigger,create synonym,create sequence to ${schema};\nbegin apex_instance_admin.add_schema(p_workspace=>'E21_APP',p_schema=>'${schema}');end;\n/\nbegin for r in (select object_name,object_type from dba_objects where owner='${framework}' and object_type in ('PACKAGE','TYPE') and status='VALID') loop execute immediate 'grant execute on ${framework}.'||r.object_name||' to ${schema}'; end loop;end;\n/`);
  if(!output.includes('APX_ADMIN_DONE')||/^\s*(ORA-|PLS-|SP2-)/m.test(output))throw Error('Fixture schema creation failed');
  const conn=await db.getConnection({user:schema,password:pw,connectString:environment.connect});conn.callTimeout=60000;
  try{
   stage='synonyms';await conn.execute(`create synonym ut for ${framework}.ut`);
   for(const name of ['ut_varchar2_list','ut_junit_reporter','ut_runner'])await conn.execute(`create synonym ${name} for ${framework}.${name}`);
   stage='fixture install';await executeSources(conn,ctx.root,cfg.install);
   const errors=await conn.execute("select name,line,text from user_errors order by name,sequence");if(errors.rows.length)throw Error('Fixture compilation failed: '+JSON.stringify(errors.rows));
   if(suite==='e6'){await conn.execute("insert into country_permissions values (:actor,'PL','Y')",{actor:schema});await conn.commit();}
   stage='versions';const versions=await conn.execute(`select ${framework}.ut.version, (select version_full from product_component_version where product like 'Oracle%Database%'), (select version_no from apex_release) from dual`);tools={...tools,utPLSQL:versions.rows[0][0],oracle:versions.rows[0][1],apex:versions.rows[0][2]};
   // Native inventory contains all installed annotated tests, before filtering execution.
   stage='discovery';const inv=await conn.execute(`select object_name,item_name,path,disabled_flag,item_description from table(ut_runner.get_suites_info(:owner)) where item_type='UT_TEST' order by object_name,item_name`,{owner:schema});
   log.push('Native discovery '+suite+': '+JSON.stringify(inv.rows));
   const discovered=inv.rows.map(([pkg,test,p,disabled,description])=>({id:(schema+'.'+pkg+'.'+test).toLowerCase(),logical:(cfg.logicalSchema+'.'+pkg+'.'+test).toLowerCase(),path:p,reportId:p.slice(0,p.lastIndexOf('.'))+'.'+(description||test.toLowerCase()),disabled:!!disabled}));
   let selector=selection.explicit?selection.explicit.replace(new RegExp('^'+cfg.logicalSchema,'i'),schema):schema+':'+cfg.path;
   if(!/^[A-Za-z0-9_.:]+$/.test(selector))throw Error('Invalid native selector');
   stage='definitions';const before=await definitions(conn);
   stage='ut.run';const r=await conn.execute(`select column_value from table(ut.run(a_path=>:selector,a_reporter=>ut_junit_reporter()))`,{selector},{maxRows:100000});
   const xml=r.rows.map(x=>x[0]).join('\n'),name=suite+'-junit.xml';fs.writeFileSync(path.join(out,name),xml+'\n');
   const tested=report(xml);results[suite]={report:name,sha256:hash(xml+'\n'),discovered,counts:{tests:tested.length,failures:tested.filter(t=>t.failed).length,errors:tested.filter(t=>t.error).length,disabled:tested.filter(t=>t.disabled).length},executed:tested,selector,sourceMethod:'Fresh isolated install from committed candidate fixture files; before/after USER_SOURCE and USER_TAB_COLUMNS/constraints/triggers digest',definitionBefore:before,definitionAfter:await definitions(conn)};
   if(results[suite].definitionAfter!==before){databaseMatch=false;status=1;}
   if(tested.some(t=>t.failed||t.error||t.disabled))status=1;
   log.push(`${suite}: ${tested.length} native tests; ${tested.filter(t=>t.failed).length} failures; ${tested.filter(t=>t.error).length} errors; ${tested.filter(t=>t.disabled).length} disabled`);
  }finally{await conn.close();}
 }
 }catch(err){status=1;databaseMatch=false;log.push(stage+': '+err.message.replaceAll(pw,'[REDACTED]'));}
 finally{
  for(const schema of made.reverse())try{
   const clean=await db.getConnection({user:schema,password:pw,connectString:environment.connect});
   try{await clean.execute(`begin apex_util.set_security_group_id(apex_util.find_security_group_id('E21_APP')); for r in (select apex_session_id from apex_workspace_sessions where user_name=user) loop apex_session.delete_session(r.apex_session_id); end loop;end;`);await clean.commit();}finally{await clean.close();}
   const result=admin(`begin apex_instance_admin.remove_schema(p_workspace=>'E21_APP',p_schema=>'${schema}');end;\n/\ndrop user ${schema} cascade;\nselect 'REMAINING:'||count(*) from dba_users where username='${schema}';\nselect 'SESSIONS:'||count(*) from apex_workspace_sessions where workspace_name='E21_APP' and user_name='${schema}';`);
   if(!result.includes('REMAINING:0')||!result.includes('SESSIONS:0')||!result.includes('APX_ADMIN_DONE')||/^\s*(ORA-|PLS-|SP2-)/m.test(result))throw Error('Cleanup invariant failed');log.push(schema+': schema, fixtures, fault trigger and APEX sessions removed');
  }catch(err){cleanup=false;status=1;log.push('Cleanup failed: '+err.message.replaceAll(pw,'[REDACTED]'));}
  fs.writeFileSync(path.join(out,'execution.log'),log.join('\n')+'\n');
 }
 return {results,cleanup,databaseMatch,exitStatus:status,environment,tools};
}
async function definitions(c){const all=[];for(const sql of ["select name,type,line,text from user_source order by name,type,line","select table_name,column_name,data_type,data_length,nullable from user_tab_columns order by table_name,column_id","select constraint_name,constraint_type,table_name,status from user_constraints order by constraint_name"]){all.push((await c.execute(sql)).rows);}return hash(JSON.stringify(all));}
module.exports={admin,statements,executeSources,runNative};
