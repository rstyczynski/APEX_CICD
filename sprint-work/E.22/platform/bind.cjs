'use strict';
// Resolve native Git/GitHub identities before database preparation. Never execute candidate host code.
const fs=require('node:fs'),path=require('node:path'),{git,exec,context,selection}=require('../lib/core.cjs');
async function main(){
 const controller=path.resolve(__dirname,'..'),root=path.join(process.env.GITHUB_WORKSPACE,'candidate'),revision=git(controller,'rev-parse','HEAD').trim(),prNumber=process.env.PR||'';
 let base,head,candidate,baseRef='',pr='';
 const resolve=ref=>{try{return git(root,'rev-parse','--verify',ref+'^{commit}').trim();}catch{return git(root,'rev-parse','--verify','refs/remotes/origin/'+ref+'^{commit}').trim();}};
 if(prNumber){
  if(!/^\d+$/.test(prNumber))throw Error('Invalid PR number');pr=prNumber;
  const current=()=>JSON.parse(exec('gh',['api',`repos/${process.env.GITHUB_REPOSITORY}/pulls/${pr}`]));let p=current();
  if(p.state!=='open'||!['develop','main'].includes(p.base.ref))throw Error('PR is not an open integration/release candidate');
  head=process.env.EXPECTED_HEAD||p.head.sha;base=process.env.EXPECTED_BASE||p.base.sha;baseRef=p.base.ref;
  if(!/^[a-f0-9]{40}$/.test(head)||!/^[a-f0-9]{40}$/.test(base))throw Error('Invalid immutable PR source identity');
  let matched=false;
  for(let i=0;i<60;i++){
   p=current();if(p.head.sha!==head||p.base.sha!==base)throw Error('PR head/base changed before testing; start fresh validation');
   git(root,'fetch','--no-tags','origin',`+refs/pull/${pr}/merge:refs/remotes/pull/${pr}/merge`);
   candidate=git(root,'rev-parse',`refs/remotes/pull/${pr}/merge`).trim();
   const parents=git(root,'rev-list','--parents','-n','1',candidate).trim().split(' ');
   if(parents.length===3&&parents[1]===base&&parents[2]===head){matched=true;break;}
   await new Promise(r=>setTimeout(r,2000));
  }
  if(!matched)throw Error('GitHub proposed merge ref did not match the identified head/base within 120 seconds');
  git(root,'checkout','--detach',candidate);
 }else{candidate=resolve('HEAD');head=candidate;base=resolve(process.env.APXTEST_BASE_INPUT);}
 process.env.APXTEST_POLICY_REPO=controller;
 const ctx=context(root,revision),sel=selection(ctx,{base});
 const required=!pr&&process.env.MODE==='selective'?sel.suites.join(','):'e5,e6';if(!required)throw Error('No suites selected for hosted test execution');
 const origin={repository:process.env.GITHUB_REPOSITORY,workflow:'.github/workflows/testing.yml',controller:revision,run:process.env.GITHUB_RUN_ID,candidate,workflowSha:process.env.GITHUB_WORKFLOW_SHA};
 const outputs={candidate,controller:revision,base,head,pr,release:String(!!pr&&baseRef==='main'),required};
 fs.appendFileSync(process.env.GITHUB_OUTPUT,Object.entries(outputs).map(([k,v])=>k+'='+v).join('\n')+'\n');
 const env={APXTEST_POLICY_COMMIT:revision,APXTEST_ROOT:root,APXTEST_UT_OWNER:'UT3',APXTEST_CONNECT:'127.0.0.1:1521/FREEPDB1',APXTEST_ADMIN_COMMAND:JSON.stringify(['docker','exec','-i','e21-db','sqlplus','-s','/ as sysdba']),APXTEST_BASE:base,APXTEST_RUN_ORIGIN:JSON.stringify(origin)};
 fs.appendFileSync(process.env.GITHUB_ENV,Object.entries(env).map(([k,v])=>k+'='+v).join('\n')+'\n');
 fs.writeFileSync(path.join(process.env.RUNNER_TEMP,'candidate-binding.json'),JSON.stringify({...outputs,origin,selection:sel},null,2)+'\n');
 console.log('Bound immutable candidate '+candidate+'; base '+base+'; head '+head+'; required '+required);
}
main().catch(e=>{console.error(e.message);process.exitCode=1;});
