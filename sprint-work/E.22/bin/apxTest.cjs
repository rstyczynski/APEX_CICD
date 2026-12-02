#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),core=require('../lib/core.cjs');
async function main(){
 const args=process.argv.slice(2),op=args.shift(),opts={};
 if(op==='--version'){console.log(require('../lib/version.cjs').identity().version);return;}
 if(!op||op==='--help'){console.log('apxTest run [--base REF --explain | --all | --suite PATH | --test PATH] [--out DIR]\napxTest verify --evidence FILE [--enforce]\nConfigure APXTEST_POLICY_COMMIT, APXTEST_ROOT, APXTEST_ADMIN_COMMAND, APXTEST_CONNECT; enforced verification also APXTEST_TRUST and APXTEST_EXPECTED_ORIGIN.');return;}
 const flags=new Set(['all','explain','enforce']);for(let i=0;i<args.length;i++){if(!args[i].startsWith('--'))throw Error('Unexpected argument '+args[i]);const key=args[i].slice(2);if(!['base','all','suite','test','out','explain','evidence','enforce','required'].includes(key))throw Error('Unknown option '+key);if(flags.has(key))opts[key]=true;else {if(!args[i+1]||args[i+1].startsWith('--'))throw Error('Missing option value '+key);opts[key]=args[++i];}}
 const root=process.env.APXTEST_ROOT||process.cwd();
 if(op==='verify'){
  if(!opts.evidence)throw Error('--evidence is required');const e=core.read(opts.evidence);
  const required=opts.required?opts.required.split(','):process.env.APXTEST_REQUIRED?process.env.APXTEST_REQUIRED.split(','):undefined;
  const result=core.verify(path.resolve(opts.evidence),{root,enforce:!!opts.enforce,trust:process.env.APXTEST_TRUST,expectedOrigin:process.env.APXTEST_EXPECTED_ORIGIN?JSON.parse(process.env.APXTEST_EXPECTED_ORIGIN):null,required});
  console.log(result.accepted?'ACCEPT: '+result.assurance:'REJECT: '+result.reasons.join('; '));if(!result.accepted){console.log('Rerun: '+result.rerun);process.exitCode=1;}return;
 }
 if(op!=='run')throw Error('Expected run or verify');
 if([opts.all,opts.suite,opts.test].filter(Boolean).length>1)throw Error('Choose exactly one of --all, --suite or --test');
 if(!opts.all&&!opts.suite&&!opts.test&&!opts.base)throw Error('Selective run requires --base');
 const ctx=core.context(root),sel=core.selection(ctx,opts);
 if(opts.explain){console.log(JSON.stringify({...sel,inputs:sel.inputs,dirty:sel.dirty},null,2));return;}
 if(sel.dirty.length)throw Error('Commit relevant staged/unstaged/untracked inputs first: '+sel.dirty.join(', '));
 if(!sel.suites.length){console.log('No tests required: all changed files are explicitly excluded. No tests passed is claimed.');return;}
 const out=path.resolve(opts.out||path.join(process.env.RUNNER_TEMP||require('node:os').tmpdir(),'apxTest-'+crypto.randomUUID()));
 if(out===ctx.root||out.startsWith(ctx.root+path.sep))throw Error('Evidence output must be outside the source snapshot');
 fs.mkdirSync(out,{recursive:true});if(fs.existsSync(path.join(out,'evidence.json')))throw Error('Evidence already exists; choose a fresh output directory');
 const tool=require('../lib/version.cjs').identity();
 const started=new Date().toISOString(),runId=crypto.randomUUID(),runner=core.runnerSnapshot();
 const result=await require('../lib/oracle.cjs').runNative(ctx,sel,out),afterInputs=core.snapshot(ctx,sel.suites);
 const evidence={origin:process.env.APXTEST_RUN_ORIGIN?JSON.parse(process.env.APXTEST_RUN_ORIGIN):null,runner,runnerAfter:core.runnerSnapshot(),format:1,runId,started,finished:new Date().toISOString(),policy:{revision:ctx.revision,sha256:ctx.policyHash},selection:sel,inputs:sel.inputs,afterInputs,freshness:core.equal(sel.inputs,afterInputs),...result,apxTest:tool,tools:{...result.tools,apxTest:tool.version},artifacts:{'execution.log':core.hash(fs.readFileSync(path.join(out,'execution.log')))}};
 if(!evidence.freshness||!core.equal(evidence.runner,evidence.runnerAfter))evidence.exitStatus=1;
 fs.writeFileSync(path.join(out,'evidence.json'),JSON.stringify(evidence,null,2)+'\n');
 console.log(fs.readFileSync(path.join(out,'execution.log'),'utf8'));console.log('Evidence: '+path.join(out,'evidence.json'));process.exitCode=evidence.exitStatus;
}
main().catch(e=>{console.error('REJECT: '+e.message);console.error('Rerun after correcting inputs: apxTest run --all --out <external-output-directory>');process.exitCode=1;});
