'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),{productionDigest}=require('../lib/definitions.cjs');
function connection(ddl,grants=[]){return {async execute(sql,args){
 if(sql==='select user from dual')return {rows:[['SCHEMA_A']]};
 if(sql.includes('from user_objects'))return {rows:[['T','TABLE','VALID','N']]};
 if(sql.includes('dbms_metadata.open')){assert(sql.includes('REMAP_SCHEMA'));return {outBinds:{ddl:JSON.stringify([ddl])}};}
 if(sql.includes('from user_tab_privs_made'))return {rows:grants};
 return {rows:[]};
}};}
test('native complete DDL and dependent grants affect definition identity',async()=>{
 const baseline=await productionDigest(connection('CREATE TABLE T (ID NUMBER PRIMARY KEY, ACTIVE CHAR(1) DEFAULT \'Y\' CHECK (ACTIVE IN (\'Y\',\'N\')))'));
 for(const ddl of ['CREATE TABLE T (ID NUMBER, ACTIVE CHAR(1))','CREATE TABLE T (ID NUMBER PRIMARY KEY, ACTIVE CHAR(1) DEFAULT \'N\')'])assert.notEqual(await productionDigest(connection(ddl)),baseline);
 assert.notEqual(await productionDigest(connection('CREATE TABLE T (ID NUMBER)',[['PUBLIC','T','SELECT','NO','NO']])),await productionDigest(connection('CREATE TABLE T (ID NUMBER)')));
});
test('unsupported production object refuses instead of disappearing',async()=>{const c=connection('');const run=c.execute;c.execute=async(sql,args)=>sql.includes('from user_objects')?{rows:[['JOB','JOB','VALID','N']]}:run(sql,args);await assert.rejects(productionDigest(c),/Unsupported production definition type/);});
