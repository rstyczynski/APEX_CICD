'use strict';
// Executing module metadata, never candidate metadata or caller environment.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
function identity(){
 const bytes=fs.readFileSync(path.join(__dirname,'../package.json')),pkg=JSON.parse(bytes),lock=JSON.parse(fs.readFileSync(path.join(__dirname,'../package-lock.json')));
 if(pkg.name!=='apxtest'||!/^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/.test(pkg.version))throw Error('Invalid executing apxTest package identity');
 if(lock.version!==pkg.version||lock.packages?.['']?.version!==pkg.version)throw Error('Executing apxTest package-lock version mismatch');
 return {name:'apxtest',version:pkg.version,manifestSha256:crypto.createHash('sha256').update(bytes).digest('hex')};
}
function verify(e){
 const actual=identity();
 return e.tools?.apxTest===actual.version&&e.apxTest?.name===actual.name&&e.apxTest?.version===actual.version&&e.apxTest?.manifestSha256===actual.manifestSha256&&e.runner?.find(x=>x.path==='package.json')?.sha256===actual.manifestSha256;
}
module.exports={identity,verify};
