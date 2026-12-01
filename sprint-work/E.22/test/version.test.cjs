'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),os=require('node:os'),crypto=require('node:crypto');
const v=require('../lib/version.cjs');
test('executing module identity ignores environment, cwd and candidate package',()=>{
 const old=process.cwd(),dir=fs.mkdtempSync(path.join(os.tmpdir(),'version-spoof-'));
 try{fs.writeFileSync(path.join(dir,'package.json'),'{"name":"apxtest","version":"99.0.0"}');process.chdir(dir);process.env.APXTEST_VERSION='99.0.0';process.env.APXTEST_ROOT=dir;const actual=v.identity(),pkg=fs.readFileSync(path.join(__dirname,'../package.json'));assert.equal(actual.version,JSON.parse(pkg).version);assert.equal(actual.manifestSha256,crypto.createHash('sha256').update(pkg).digest('hex'));assert.notEqual(actual.version,'99.0.0');}
 finally{process.chdir(old);delete process.env.APXTEST_VERSION;delete process.env.APXTEST_ROOT;fs.rmSync(dir,{recursive:true,force:true});}
});
test('version, manifest and recorded runner must agree; absent and forged metadata refused',()=>{
 const x=v.identity(),e={apxTest:x,tools:{apxTest:x.version},runner:[{path:'package.json',sha256:x.manifestSha256}]};assert(v.verify(e));
 for(const field of ['apxTest','tools','runner']){const bad=structuredClone(e);delete bad[field];assert.equal(v.verify(bad),false,field);}
 for(const [field,value] of [['version','99.0.0'],['manifestSha256','0'.repeat(64)],['name','candidate']]){const bad=structuredClone(e);bad.apxTest[field]=value;assert.equal(v.verify(bad),false,field);}
 const bad=structuredClone(e);bad.tools.apxTest='99.0.0';assert.equal(v.verify(bad),false);
});
test('invalid module identity and package-lock mismatch fail closed in an isolated tool copy',()=>{
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'version-invalid-'));fs.mkdirSync(path.join(dir,'lib'));fs.copyFileSync(path.join(__dirname,'../lib/version.cjs'),path.join(dir,'lib/version.cjs'));const isolated=require(path.join(dir,'lib/version.cjs'));
 try{for(const version of ['','01.2.3','1.2','1.2.3-extra']){fs.writeFileSync(path.join(dir,'package.json'),JSON.stringify({name:'apxtest',version}));fs.writeFileSync(path.join(dir,'package-lock.json'),'{}');assert.throws(()=>isolated.identity(),/Invalid executing/);}
 fs.writeFileSync(path.join(dir,'package.json'),'{"name":"apxtest","version":"1.2.3"}');fs.writeFileSync(path.join(dir,'package-lock.json'),'{"version":"1.2.4","packages":{"":{"version":"1.2.4"}}}');assert.throws(()=>isolated.identity(),/package-lock/);}
 finally{fs.rmSync(dir,{recursive:true,force:true});}
});
