'use strict';
// One read-only Oracle observation after native upgrade/repeat; no deployment logic.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../..'),controller=path.resolve(process.env.E24_VERIFIER_ROOT||path.join(root,'.local-apex/e24-approved-controller'));
const db=require(path.join(controller,'node_modules/oracledb')),{productionDigest}=require(path.join(controller,'lib/definitions.cjs'));
(async()=>{
 const p=JSON.parse(fs.readFileSync(process.env.E24_PRIVATE_FILE)),e=JSON.parse(fs.readFileSync(path.join(root,'progress/E.24/tests/hosted-green/authenticated-evidence-46956295774/evidence.json'))),conn=await db.getConnection(p.target);
 try{
  const identity=(await conn.execute("select user,sys_context('USERENV','CON_NAME') from dual")).rows[0];assert.deepEqual(identity,['E24_TARGET','E24CLIPDB']);
  const actual=await productionDigest(conn);assert.equal(actual,e.results.e6.expectedDefinition);
  const rows=(await conn.execute("select r.country_code,r.request_key,r.greeting_text,r.actor,a.country_code,a.request_key,a.actor from greeting_requests r full outer join greeting_audit a on a.country_code=r.country_code and a.request_key=r.request_key where r.request_key like 'E24-RETAIN-%' or a.request_key like 'E24-RETAIN-%' order by r.request_key,a.request_key")).rows;
  const expected=Array.from({length:20},(_,i)=>{const key='E24-RETAIN-'+String(i+1).padStart(2,'0');return ['PL',key,'Retained greeting '+(i+1),'E24_USER','PL',key,'E24_USER'];});
  assert.deepEqual(rows,expected,'Every expected retained request/audit key and field must match exactly');
  fs.writeFileSync(path.join(root,'progress/E.24/tests/qualification/local-definition.json'),JSON.stringify({candidate:e.selection.candidate,identity,expected:e.results.e6.expectedDefinition,actual,definitionMatches:true,method:'Actual Oracle DBMS_METADATA and full expected row-set comparison after native upgrade and identical archive repeat',retainedRows:rows,exactRetainedRowsMatch:true},null,2)+'\n');
  console.log('PASS actual post-repeat definitions and all fields/keys of twenty exact expected request/audit pairs');
 }finally{await conn.close();}
})().catch(err=>{console.error(err.message);process.exitCode=1;});
