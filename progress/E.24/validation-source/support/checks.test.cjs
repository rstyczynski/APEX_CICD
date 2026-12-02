const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const os=require('node:os');
const path=require('node:path');
const crypto=require('node:crypto');
const {check}=require('./checks.cjs');
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'e19-check-'));
function write(name,text){const p=path.join(dir,name);fs.writeFileSync(p,text);return p;}
process.on('exit',()=>fs.rmSync(dir,{recursive:true,force:true}));
test('tool requires log and matching native metadata',()=>{
 const log=write('tool','SQLcl: Release 25.4.1.0 Production Build: 25.4.1.022.0618');
 const config=write('config',JSON.stringify({sqlcl:{version:'25.4.1.0'}}));
 assert.equal(check('tool',{log,config}),true);
 assert.throws(()=>check('tool',{log}));
 assert.throws(()=>check('tool',{log,config:write('badconfig','{}')}));
 assert.throws(()=>check('tool',{log:write('wrongtool','25.3'),config}));
});
test('output rejects error signatures and empty/missing files',()=>{
 assert.equal(check('output',{log:write('ok','Successful native operation')}),true);
 for(const text of ['','ORA-00942: missing','\x1b[31mPLS-00103','SP2-001','ERROR failure','Error starting at line','Unknown Command','Expected a subcommand','Errors: 2']) assert.throws(()=>check('output',{log:write('error',text)}));
 assert.throws(()=>check('output',{}));
});
test('provenance explicit checks reject substitutions and malformed evidence',()=>{
 const archive=write('artifact','qualified bytes');
 const source='a'.repeat(40),build='25.4.1.022.0618';
 const receipt=write('receipt',JSON.stringify({source,build,sha256:crypto.createHash('sha256').update('qualified bytes').digest('hex')}));
 const input={archive,receipt,source,build};
 assert.equal(check('provenance',input),true);
 for(const patch of [{source:'b'.repeat(40)},{source:''},{build:'wrong'},{archive:write('altered','changed')},{receipt:write('malformed','{')},{receipt:undefined}]) assert.throws(()=>check('provenance',{...input,...patch}));
});
test('candidate binds open PR and valid source identities',()=>{
 const event=write('event',JSON.stringify({state:'open',base:{ref:'main',sha:'a'.repeat(40)},head:{sha:'b'.repeat(40)}}));
 assert.equal(check('candidate',{event}),true);
 for(const value of ['{}','{',JSON.stringify({state:'closed'}),JSON.stringify({state:'open',base:{ref:'main',sha:'wrong'},head:{sha:'b'.repeat(40)}})])assert.throws(()=>check('candidate',{event:write('bad-event',value)}));
 assert.throws(()=>check('candidate',{}));
});
test('trusted review binds exact sole candidate file and decision',()=>{
 const sql=write('sql','select 1 from dual');const changed=write('changed','["candidate.sql"]');
 const report=write('report',JSON.stringify({decision:'accept',sql_sha256:crypto.createHash('sha256').update('select 1 from dual').digest('hex')}));
 const input={sql,changed,report};assert.equal(check('review',input),true);
 for(const patch of [{changed:write('wrong-files','["candidate.sql","other"]')},{report:write('reject','{"decision":"reject"}')},{sql:write('different-sql','select 2 from dual')},{report:write('bad-report','{')},{sql:undefined}])assert.throws(()=>check('review',{...input,...patch}));
});

test('APEXlang native refusals cannot look like successful partial export',()=>{
 for(const text of ['APEXlang export target has tracked or untracked Git changes: src/database/app. Commit, stash, or remove those changes before re-exporting.\nExported 12 objects','Failed to export APEXlang application_id = 812103','APEXlang Import Errors:\nImport did not complete','Unable to render the settings in a table format due to an error in the printing process']){
  assert.throws(()=>check('output',{log:write('apexlang-error',text)}));
 }
});
