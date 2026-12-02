'use strict';
// Measurement only: observe actual test fixture directory creation without changing its behavior.
const fs=require('node:fs'),original=fs.mkdtempSync,counts={};
fs.mkdtempSync=function(prefix,...args){const result=original.call(this,prefix,...args);for(const name of ['apxtest-contract-','apxtest-report-','version-spoof-','version-invalid-'])if(String(prefix).includes(name))counts[name]=(counts[name]||0)+1;return result;};
process.on('exit',()=>console.log('E22_FIXTURE_SETUPS '+JSON.stringify(counts)));
