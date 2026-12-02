'use strict';
// One read-only Oracle observation after native upgrade/repeat; no deployment control.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const root=path.resolve(__dirname,'../..'),controller=path.join(root,'.local-apex/e25-approved-controller');
const db=require(path.join(controller,'node_modules/oracledb')),{productionDigest}=require(path.join(controller,'lib/definitions.cjs'));
(async()=>{const p=JSON.parse(fs.readFileSync(process.env.E25_PRIVATE_FILE)),m=JSON.parse(fs.readFileSync(path.join(__dirname,'tests/executions.json'))),role=process.env.E25_RECEIPT_ROLE||'release',native=path.join(__dirname,m[role].directory,'native-e24-'+m[role].run),baseline=JSON.parse(fs.readFileSync(path.join(native,'source-baseline.json'))),conn=await db.getConnection(p.target);
 try{
  const identity=(await conn.execute("select user,sys_context('USERENV','CON_NAME') from dual")).rows[0];assert.deepEqual(identity,['E24_TARGET','E25PDB']);const actual=await productionDigest(conn);assert.equal(actual,baseline.sha256);
  const rows=(await conn.execute("select r.country_code,r.request_key,r.greeting_text,r.actor,a.country_code,a.request_key,a.actor from greeting_requests r full outer join greeting_audit a on a.country_code=r.country_code and a.request_key=r.request_key where r.request_key like 'E25-RETAIN-%' or a.request_key like 'E25-RETAIN-%' order by r.request_key,a.request_key")).rows;
  const expected=Array.from({length:20},(_,i)=>{const key='E25-RETAIN-'+String(i+1).padStart(2,'0');return ['PL',key,'E25 retained greeting '+(i+1),'E24_USER','PL',key,'E24_USER'];});assert.deepEqual(rows,expected,'Every expected retained key and field');
  const ui=(await conn.execute("select r.country_code,r.request_key,r.greeting_text,r.actor,a.country_code,a.request_key,a.actor from greeting_requests r join greeting_audit a on a.country_code=r.country_code and a.request_key=r.request_key where r.request_key='E25-UI-01'")).rows;assert.deepEqual(ui,[['PL','E25-UI-01','Hello APEXlang replay','E24_USER','PL','E25-UI-01','E24_USER']]);
  const archiveSha256=crypto.createHash('sha256').update(fs.readFileSync(path.join(native,'e24-cli-0.2.0.zip'))).digest('hex');
  fs.writeFileSync(path.join(__dirname,'tests',process.env.E25_RETENTION_OUTPUT||'retention-final.json'),JSON.stringify({candidate:role==='release'?m.releaseCandidate:m.candidate,archiveSha256,identity,expected:baseline.sha256,actual,definitionMatches:true,method:'Actual Oracle DBMS_METADATA and full expected row-set comparison after native upgrade/repeat',retainedRows:rows,exactRetainedRowsMatch:true,browserPairPreserved:true,nativeRepeat:process.env.E25_REPEATED==='true'},null,2)+'\n');
  console.log('PASS actual owned E25PDB definitions, twenty exact retained request/audit pairs and exact browser-created pair');
 }finally{await conn.close();}
})().catch(err=>{console.error(err.message);process.exitCode=1;});
