'use strict';
// Retain actual hosted records; this evidence helper never publishes acceptance or mutates targets.
const fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'../..'),dir=path.join(__dirname,'tests'),ledgerFile=path.join(dir,'hosted-ledger.json'),ledger=JSON.parse(fs.readFileSync(ledgerFile));
function gh(args){return execFileSync('gh',args,{encoding:'utf8',timeout:120000,maxBuffer:64*1024*1024});}
for(const [name,r] of Object.entries(ledger.runs)){
 if(!r.id){console.log(name+': pending run identity');continue;}
 const run=JSON.parse(gh(['api',`repos/${ledger.repository}/actions/runs/${r.id}`]));fs.writeFileSync(path.join(dir,name+'-run.json'),JSON.stringify(run,null,2)+'\n');
 if(run.status!=='completed'){console.log(name+': '+run.status);continue;}
 if(run.conclusion!==r.expected)throw Error(name+': expected '+r.expected+', observed '+run.conclusion);
 if(name==='equivalence'){console.log(name+': successful actual workflow matrix');continue;}
 const target=path.join(dir,r.artifact);if(!fs.existsSync(path.join(target,'evidence.json'))){fs.mkdirSync(target,{recursive:true});gh(['run','download',String(r.id),'--repo',ledger.repository,'-n',(r.expected==='failure'?'raw-feedback-':'accepted-evidence-')+r.id,'-D',target]);}
 const e=JSON.parse(fs.readFileSync(path.join(target,'evidence.json')));
 if(r.expected==='failure'){r.head=run.head_sha;console.log(name+': retained native assertion failure');continue;}
 if(r.base&&e.selection.base!==(e.selection.all?e.selection.candidate:r.base))throw Error(name+': unexpected immutable baseline');
 if(r.head){const commit=JSON.parse(gh(['api',`repos/${ledger.repository}/git/commits/${e.selection.candidate}`]));if(commit.parents.length!==2||commit.parents[0].sha!==r.base||commit.parents[1].sha!==r.head)throw Error(name+': proposed merge parents mismatch');}
 if(r.candidate&&r.candidate!==e.selection.candidate)throw Error(name+': requested immutable candidate mismatch');
 if(!r.workflowSha||e.origin.workflowSha!==r.workflowSha)throw Error(name+': independently expected workflow source mismatch');
 r.candidate=e.selection.candidate;
 if(!fs.existsSync(path.join(target,'job-verification.json')))fs.copyFileSync(path.join(target,'evidence.json.verification.json'),path.join(target,'job-verification.json'));
 if(name.endsWith('recovery')){
  const feedback=path.join(dir,r.artifact+'-feedback');if(!fs.existsSync(path.join(feedback,'evidence.json'))){fs.mkdirSync(feedback,{recursive:true});gh(['run','download',String(r.id),'--repo',ledger.repository,'-n','accepted-feedback-'+r.id,'-D',feedback]);}
 }
 if(name==='release'){
  const native=path.join(dir,'native-release');if(!fs.existsSync(path.join(native,'native-history.bundle'))){fs.mkdirSync(native,{recursive:true});gh(['run','download',String(r.id),'--repo',ledger.repository,'-n','native-qualification-'+r.id,'-D',native]);}
 }
 console.log(name+': retained native authenticated reports for '+r.candidate);
}
fs.writeFileSync(ledgerFile,JSON.stringify(ledger,null,2)+'\n');
