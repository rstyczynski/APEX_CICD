'use strict';
const fs=require('node:fs'),path=require('node:path'),{verify}=require('../lib/core.cjs');
function execute(input){return verify(path.resolve(input.evidence),{root:input.root,policyRevision:input.policy,enforce:true,trust:input.trust,expectedOrigin:JSON.parse(input.origin),required:input.required.split(',')});}
if(require.main===module){try{const input=Object.fromEntries(['evidence','root','policy','trust','origin','required'].map(k=>[k,process.env['INPUT_'+k.toUpperCase()]]));const result=execute(input);if(process.env.GITHUB_OUTPUT)fs.appendFileSync(process.env.GITHUB_OUTPUT,'accepted='+result.accepted+'\n');console.log(result.accepted?'ACCEPT: '+result.assurance:'REJECT: '+result.reasons.join('; '));if(!result.accepted){console.log('Rerun: '+result.rerun);process.exitCode=1;}}catch(err){console.error('REJECT: '+err.message);console.error('Rerun after correcting inputs: apxTest run --all --out <external-output-directory>');process.exitCode=1;}}
module.exports={execute};
