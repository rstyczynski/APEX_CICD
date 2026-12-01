'use strict';
const fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const root=path.resolve(__dirname,'../../..'),core=require(root+'/sprint-work/E.21/lib/core.cjs');
const clone=fs.mkdtempSync(path.join(os.tmpdir(),'e21-broken-symlink-'));
core.exec('git',['clone','--quiet',root+'/.local-apex/e21-fixes',clone]);
const revision=core.git(clone,'rev-parse','HEAD').trim(),ctx=core.context(clone,revision);
fs.symlinkSync('absent-source.sql',path.join(clone,'fixtures/e6/new-broken.sql'));
const inputs=core.snapshot(ctx,['e5','e6']),dirty=core.dirty(ctx,['e5','e6']);
const result=core.verify(path.join(__dirname,'native-final-matrix/run-zUmLhJyD/bulk/evidence.json'),{root:clone,policyRevision:revision});
console.log(JSON.stringify({kind:'Actual disposable-Git probe; no new Oracle run',revision,untracked:core.git(clone,'ls-files','--others','--exclude-standard').trim(),lstatIsSymlink:fs.lstatSync(path.join(clone,'fixtures/e6/new-broken.sql')).isSymbolicLink(),snapshotContainsNewPath:inputs.some(v=>v.path==='fixtures/e6/new-broken.sql'),dirty,result},null,2));
if(result.accepted){console.log('REPRODUCED: new scoped broken symlink incorrectly accepts earlier evidence');process.exitCode=2;}
else console.log('CORRECTED: new scoped broken symlink refuses earlier evidence');
