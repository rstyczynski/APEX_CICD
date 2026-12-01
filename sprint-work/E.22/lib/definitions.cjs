'use strict';
// Oracle owns DDL extraction. This adapter canonicalizes disposable identities only.
const db=require('oracledb'),{hash}=require('./core.cjs');
const harness=new Set(['TEST_HELLO_ENTRY_API','TEST_ENTRY_PRESERVATION','TEST_SECURE_GREETINGS','TEST_SECURE_TRANSACTIONS','TEST_AUDIT_FAILURE','CALLER_MARKERS','UT','UT_VARCHAR2_LIST','UT_JUNIT_REPORTER','UT_RUNNER']);
const tracking=new Set(['DATABASECHANGELOG','DATABASECHANGELOGLOCK','DATABASECHANGELOG_ACTIONS','DATABASECHANGELOG_ACTIONS_TRG','DATABASECHANGELOG_DETAILS']);
const supported=new Set(['TABLE','INDEX','SEQUENCE','PACKAGE','PACKAGE BODY','PROCEDURE','FUNCTION','TRIGGER','VIEW','SYNONYM','TYPE','TYPE BODY']);
function ignored(name){return harness.has(name)||tracking.has(name);}
async function definitions(conn,{includeHarness=false}={}){
 const owner=(await conn.execute('select user from dual')).rows[0][0];
 const objects=(await conn.execute('select object_name,object_type,status,generated from user_objects order by object_type,object_name')).rows;
 const generated=(await conn.execute("select constraint_name from user_constraints where generated='GENERATED NAME' order by constraint_name")).rows.map(r=>r[0]);
 const constraintIndexes=new Set((await conn.execute("select index_name from user_constraints where index_name is not null")).rows.map(r=>r[0]));
 const identitySequences=new Set((await conn.execute('select sequence_name from user_tab_identity_cols')).rows.map(r=>r[0]));
 const lobIndexes=new Set((await conn.execute('select index_name from user_lobs')).rows.map(r=>r[0]));
 const parts=[];
 for(const [name,type,status,generatedObject]of objects){
  if((includeHarness?tracking.has(name):ignored(name))||identitySequences.has(name)||constraintIndexes.has(name)||lobIndexes.has(name)||type==='LOB')continue;
  if(!supported.has(type))throw Error('Unsupported production definition type: '+type+' '+name);
  if(generatedObject==='Y')throw Error('Unsupported generated definition: '+type+' '+name);
  const r=await conn.execute(`declare h number; m number; d number; ddls sys.ku$_ddls; begin
   h:=dbms_metadata.open(:kind);
   dbms_metadata.set_filter(h,'SCHEMA',user);dbms_metadata.set_filter(h,'NAME',:name);
   m:=dbms_metadata.add_transform(h,'MODIFY');dbms_metadata.set_remap_param(m,'REMAP_SCHEMA',user,'APXTEST_SCHEMA');
   d:=dbms_metadata.add_transform(h,'DDL');
   if :kind in ('TABLE','INDEX') then dbms_metadata.set_transform_param(d,'SEGMENT_ATTRIBUTES',false);end if;
   if :kind='TABLE' then dbms_metadata.set_transform_param(d,'CONSTRAINTS_AS_ALTER',true);end if;
   ddls:=dbms_metadata.fetch_ddl(h);
   select json_arrayagg(ddlText returning clob) into :ddl from table(ddls);
   dbms_metadata.close(h);
   exception when others then if h is not null then dbms_metadata.close(h);end if;raise;end;`,
  {kind:type.replaceAll(' ','_'),name,ddl:{dir:db.BIND_OUT,type:db.CLOB}});
  const lob=r.outBinds.ddl;let json=typeof lob==='string'?lob:await lob?.getData();if(!json)throw Error('Missing native DDL for '+name);
  let statements=JSON.parse(json);if(!Array.isArray(statements)||!statements.length)throw Error('Missing native DDL statements for '+name);
  // Only Oracle-generated constraint names are immaterial; preserve user-named constraints.
  statements=statements.map(ddl=>{for(const n of generated)ddl=ddl.replaceAll('"'+n+'"','"APX_GENERATED"');return ddl.trim();}).sort();
  parts.push({name,type,status,ddl:statements});
 }
 // Grants are dependent metadata: include all outgoing object/column grants explicitly.
 const grants=(await conn.execute('select grantee,table_name,privilege,grantable,hierarchy from user_tab_privs_made order by grantee,table_name,privilege,grantable,hierarchy')).rows;
 const columnGrants=(await conn.execute('select grantee,table_name,column_name,privilege,grantable from user_col_privs_made order by grantee,table_name,column_name,privilege,grantable')).rows;
 const result={format:2,objects:parts,grants:grants.filter(r=>!ignored(r[1])).map(r=>r.map((v,i)=>i===1&&v===owner&&r[2]==='INHERIT PRIVILEGES'?'APXTEST_SCHEMA':v)),columnGrants:columnGrants.filter(r=>!ignored(r[1]))};
 return result;
}
// Oracle invalidates dependents after GRANT/REVOKE without changing their source.
// Retain observed validity separately; native compilation/execution proves usability.
function definitionHash(value){return hash(JSON.stringify({...value,objects:value.objects.map(({status,...object})=>object)}));}
async function productionDigest(conn){return definitionHash(await definitions(conn));}
module.exports={definitions,definitionHash,productionDigest};
