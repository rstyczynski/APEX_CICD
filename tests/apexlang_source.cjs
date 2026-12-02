'use strict';
// Read-only source identity check; no environment/lifecycle orchestration.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),{execFileSync}=require('node:child_process'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),p=JSON.parse(fs.readFileSync(path.join(root,'progress/E.24/validation-source/active-provenance.json'))),source=path.resolve(process.env.E24_VERIFIER_ROOT||path.join(root,'.local-apex/e24-approved-controller'));
const git=(...args)=>execFileSync('git',['-C',source,...args],{encoding:'utf8'}).trim();
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
assert.equal(git('rev-parse','--show-toplevel'),source,'Use the independent frozen controller checkout');
assert.equal(git('rev-parse','HEAD'),p.controller,'Controller differs from current qualification');
assert.equal(git('status','--porcelain','--untracked-files=no'),'','Tracked controller inputs changed');
for(const f of p.files)assert.equal(hash(fs.readFileSync(path.join(source,f.path))),f.sha256,'Controller bytes differ: '+f.path);
assert.equal(hash(fs.readFileSync(path.join(root,p.bundle))),p.bundleSha256,'Retained controller bundle differs');
require(path.join(source,'node_modules/oracledb'));console.log(source);
