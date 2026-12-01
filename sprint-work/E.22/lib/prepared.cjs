'use strict';
// Adapter for targets prepared by visible native SQLcl PROJECT workflow steps.
const fs=require('node:fs'),path=require('node:path'),db=require('oracledb'),{hash,read,report,equal}=require('./core.cjs');
const {productionDigest}=require('./definitions.cjs');
async function runPrepared(ctx,selection,out){
 const privateInput=read(process.env.APXTEST_PREPARED_JSON),log=[],results={};let cleanup=true,databaseMatch=true,status=0,tools={node:process.version,oracledb:db.versionString};
 if(privateInput.source!==selection.candidate)throw Error('Native prepared source identity mismatch');
 if(privateInput.build!=='25.4.1.022.0618'||privateInput.method!=='SQLcl PROJECT packaged migrations')throw Error('Unqualified native preparation');
 const {executeSources}=require('./oracle.cjs');
 for(const suite of selection.suites){const cfg=ctx.policy.suites[suite],p=privateInput.suites[suite];let conn,testsInstalled=false;
  try{
   if(!p||!p.archiveSha256||!p.expectedDefinition||privateInput.baseline?.source!==selection.candidate||privateInput.baseline?.method!=='independent committed-source authoring before native deployment')throw Error('Independent native archive/source baseline missing');
   conn=await db.getConnection({user:p.schema,password:p.password,connectString:p.connect});conn.callTimeout=60000;
   const definitionBefore=await productionDigest(conn);
   if(definitionBefore!==p.expectedDefinition)throw Error('Native installed definitions mismatch independent committed-source baseline');
   const ut=privateInput.framework;
   if(!/^[A-Z][A-Z0-9_]*$/.test(ut))throw Error('Invalid framework');
   testsInstalled=true;
   for(const name of ['ut','ut_varchar2_list','ut_junit_reporter','ut_runner'])await conn.execute(`create or replace synonym ${name} for ${ut}.${name}`);
   await executeSources(conn,ctx.root,cfg.testFiles);
   if(suite==='e5'){const n=await conn.execute("select count(*) from hello_entries where entry_text='unrelated sentinel'");if(n.rows[0][0]!==0)throw Error('Test sentinel collision');await conn.execute("insert into hello_entries(entry_text,active) values ('unrelated sentinel','Y')");await conn.commit();}
   if(suite==='e6'){await conn.execute("insert into country_permissions values (:actor,'PL','Y')",{actor:p.schema});await conn.commit();}
   const versions=await conn.execute(`select ${ut}.ut.version,(select version_full from product_component_version where product like 'Oracle%Database%'),(select version_no from apex_release) from dual`);tools={...tools,utPLSQL:versions.rows[0][0],oracle:versions.rows[0][1],apex:versions.rows[0][2],sqlcl:privateInput.build};
   const inv=await conn.execute("select object_name,item_name,path,disabled_flag,item_description from table(ut_runner.get_suites_info(:owner)) where item_type='UT_TEST' order by object_name,item_name",{owner:p.schema});
   const discovered=inv.rows.map(([pkg,test,pth,disabled,description])=>({id:(p.schema+'.'+pkg+'.'+test).toLowerCase(),logical:(cfg.logicalSchema+'.'+pkg+'.'+test).toLowerCase(),path:pth,reportId:pth.slice(0,pth.lastIndexOf('.'))+'.'+(description||test.toLowerCase()),disabled:!!disabled}));
   const selector=p.schema+':'+cfg.path,r=await conn.execute('select column_value from table(ut.run(a_path=>:selector,a_reporter=>ut_junit_reporter()))',{selector},{maxRows:100000}),xml=r.rows.map(x=>x[0]).join('\n')+'\n',name=suite+'-junit.xml';fs.writeFileSync(path.join(out,name),xml);const tests=report(xml);
   results[suite]={report:name,sha256:hash(xml),discovered,counts:{tests:tests.length,failures:tests.filter(t=>t.failed).length,errors:tests.filter(t=>t.error).length,disabled:tests.filter(t=>t.disabled).length},executed:tests,selector,sourceMethod:privateInput.method,baseline:privateInput.baseline,archiveSha256:p.archiveSha256,expectedDefinition:p.expectedDefinition,definitionBefore,definitionAfter:await productionDigest(conn)};
   if(results[suite].definitionAfter!==p.expectedDefinition)throw Error('Native definitions changed during tests');if(tests.some(t=>t.failed||t.error||t.disabled))status=1;
   log.push(`${suite}: ${tests.length} tests against native packaged migrations; failures=${tests.filter(t=>t.failed).length}, errors=${tests.filter(t=>t.error).length}`);
  }catch(err){databaseMatch=false;status=1;log.push(suite+': '+err.message);}
  finally{if(conn){try{
   await conn.rollback();if(testsInstalled){await conn.execute("begin apex_util.set_security_group_id(apex_util.find_security_group_id('E21_APP'));for r in (select apex_session_id from apex_workspace_sessions where user_name=user) loop apex_session.delete_session(r.apex_session_id);end loop;end;");
   for(const [name,type]of (await conn.execute("select object_name,object_type from user_objects where object_name like 'TEST!_%' escape '!' and object_type in ('PACKAGE','TRIGGER')")).rows)await conn.execute('drop '+type+' '+name);
   if(suite==='e5')await conn.execute("delete from hello_entries where entry_text='unrelated sentinel'");
   if(suite==='e6'){await conn.execute("delete from country_permissions where user_name=user");await conn.execute('drop table caller_markers purge');}
   await conn.commit();if(await productionDigest(conn)!==p.expectedDefinition)throw Error('Post-cleanup production definition mismatch');
   log.push(suite+': test packages/fault/session/fixtures removed; native production definitions preserved');}
  }catch(err){cleanup=false;status=1;log.push('Cleanup: '+err.message);}finally{await conn.close();}}}
 }
 fs.writeFileSync(path.join(out,'execution.log'),log.join('\n')+'\n');return {results,cleanup,databaseMatch,exitStatus:status,tools,environment:{pdb:'FREEPDB1',application:812103,schemas:selection.suites.map(s=>privateInput.suites[s].schema),qualification:privateInput.phase,preparation:privateInput.method,nativeProjectCommit:privateInput.nativeProjectCommit}};
}
module.exports={productionDigest,runPrepared};
