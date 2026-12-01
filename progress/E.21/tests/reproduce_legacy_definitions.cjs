'use strict';
// Attributable replay of the pre-correction digest on an actual disposable Oracle schema.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),crypto=require('node:crypto'),{execFileSync}=require('node:child_process'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../../..'),base=path.join(root,'sprint-work/E.21'),core=require(base+'/lib/core.cjs'),db=require(base+'/node_modules/oracledb'),{admin,executeSources}=require(base+'/lib/oracle.cjs'),{productionDigest}=require(base+'/lib/definitions.cjs');
(async()=>{
const revision='a9703ee58103cffcaeb73a59d2a2c6be52918703',source=execFileSync('git',['show',revision+':sprint-work/E.21/lib/prepared.cjs'],{cwd:root,encoding:'utf8'}),body=source.slice(source.indexOf('async function productionDigest'),source.indexOf('async function runPrepared'));
assert(body.includes('user_source')&&!body.includes('user_constraints'));
const legacy=vm.runInNewContext('('+body.trim()+')',{hash:core.hash,JSON}),schema='E21_L'+crypto.randomBytes(5).toString('hex').toUpperCase(),pw='Aa1_'+crypto.randomBytes(20).toString('hex');let c;
try{admin(`create user ${schema} identified by "${pw}" quota 30m on users;\ngrant create session,create table,create procedure,create sequence to ${schema};`);c=await db.getConnection({user:schema,password:pw,connectString:'127.0.0.1:1521/FREEPDB1'});await executeSources(c,base,['fixtures/e5/schema.sql','fixtures/e5/api.sql']);
const before={legacy:await legacy(c),corrected:await productionDigest(c)};await c.execute('alter table hello_entries disable constraint hello_text_valid');
const after={legacy:await legacy(c),corrected:await productionDigest(c)};assert.equal(before.legacy,after.legacy);assert.notEqual(before.corrected,after.corrected);
fs.writeFileSync(path.join(__dirname,'legacy-definition-reproduction.json'),JSON.stringify({legacyRevision:revision,realOracle:true,action:'disable HELLO_TEXT_VALID; package bodies and column names/types unchanged',before,after,legacyMissedDrift:true,correctedDetectedDrift:true},null,2)+'\n');console.log('PASS actual Oracle reproduction: legacy digest misses constraint drift; corrected native definition identity detects it');
}finally{if(c)await c.close();admin(`drop user ${schema} cascade;`);}
})().catch(e=>{console.error(e.message);process.exitCode=1;});
