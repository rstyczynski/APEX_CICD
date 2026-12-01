'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),{spawnSync}=require('node:child_process');
const ignore=require('ignore'),{XMLParser,XMLValidator}=require('fast-xml-parser');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
function exec(cmd,args,opts={}){const p=spawnSync(cmd,args,{encoding:'utf8',timeout:120000,maxBuffer:64*1024*1024,...opts});if(p.error||p.status!==0)throw Error(`${cmd} failed (${p.status}): ${(p.stderr||p.error?.message||p.stdout||'').slice(-1500)}`);return p.stdout;}
const git=(cwd,...args)=>exec('git',['-C',cwd,...args]);
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function runnerSnapshot(){const root=path.resolve(__dirname,'..'),result=[];function add(relative){const full=path.join(root,relative);for(const n of fs.readdirSync(full).sort()){const rel=relative+'/'+n,p=path.join(root,rel);if(fs.statSync(p).isDirectory())add(rel);else result.push({path:rel,sha256:hash(fs.readFileSync(p))});}}for(const dir of ['lib','bin','action'])add(dir);for(const p of ['package.json','package-lock.json'])result.push({path:p,sha256:hash(fs.readFileSync(path.join(root,p)))});return result;}
function context(root,revision){
 root=git(root,'rev-parse','--show-toplevel').trim();
 revision=revision||process.env.APXTEST_POLICY_COMMIT||git(root,'config','--get','apxtest.policyRevision').trim();
 if(!/^[a-f0-9]{40}$/.test(revision))throw Error('An independently approved immutable APXTEST_POLICY_COMMIT is required');
 const policyRepo=process.env.APXTEST_POLICY_REPO||root;
 const policy=JSON.parse(git(policyRepo,'show',`${revision}:policy/apxtest.json`));
 const exclusions=git(policyRepo,'show',`${revision}:.testignore`);
 for(const file of ['policy/apxtest.json','.testignore']){
  if(!fs.existsSync(path.join(root,file))||hash(fs.readFileSync(path.join(root,file)))!==hash(git(policyRepo,'show',`${revision}:${file}`)))throw Error(`Policy change requires independent approval: ${file}`);
 }
 return {root,policy,revision,exclusions,policyHash:hash(JSON.stringify(policy)+'\n'+exclusions)};
}
function belongs(file,prefixes){return prefixes.some(p=>p.endsWith('/')?(file===p.slice(0,-1)||file.startsWith(p)):file===p);}
function files(root){return [...new Set((git(root,'ls-files','-z','--cached','--others','--exclude-standard')+git(root,'ls-files','-z','--others','--ignored','--exclude-standard')).split('\0').filter(Boolean))].sort();}
function prefixes(ctx,suites){return [...new Set([...ctx.policy.shared,...suites.flatMap(s=>ctx.policy.suites[s]?.scope||[])])];}
function snapshot(ctx,suites){const scope=prefixes(ctx,suites),result=[];for(const f of files(ctx.root)){
 if(!belongs(f,scope))continue;const p=path.join(ctx.root,f);let st;try{st=fs.lstatSync(p);}catch(error){if(error.code==='ENOENT')continue;throw error;}if(!st.isFile()&&!st.isSymbolicLink())throw Error('Nonregular input '+f);
 result.push({path:f,mode:st.isSymbolicLink()?'120000':st.mode&0o111?'100755':'100644',sha256:hash(st.isSymbolicLink()?fs.readlinkSync(p):fs.readFileSync(p))});
 }return result;}
const blobHashes=new Map();
function objectInput(ctx,mode,oid,file){
 if(!['100644','100755'].includes(mode))throw Error('Unsupported scoped Git mode '+mode+': '+file+'; use committed regular files');
 if(!blobHashes.has(oid))blobHashes.set(oid,hash(exec('git',['-C',ctx.root,'cat-file','blob',oid],{encoding:null})));
 return {path:file,mode,sha256:blobHashes.get(oid)};
}
function committedSnapshot(ctx,suites,revision){
 const scope=prefixes(ctx,suites),result=[];
 // ls-tree/cat-file do not consult assume-unchanged or skip-worktree flags.
 for(const entry of git(ctx.root,'ls-tree','-r','-z',revision).split('\0').filter(Boolean)){
  const tab=entry.indexOf('\t'),[mode,type,oid]=entry.slice(0,tab).split(' '),file=entry.slice(tab+1);
  if(belongs(file,scope))result.push(objectInput(ctx,mode,oid,file));
 }return result.sort((a,b)=>a.path<b.path?-1:a.path>b.path?1:0);
}
function dirty(ctx,suites,revision=git(ctx.root,'rev-parse','HEAD').trim()){
 const expected=committedSnapshot(ctx,suites,revision),work=snapshot(ctx,suites),index=[],scope=prefixes(ctx,suites);
 for(const entry of git(ctx.root,'ls-files','--stage','-z').split('\0').filter(Boolean)){
  const tab=entry.indexOf('\t'),[mode,oid,stage]=entry.slice(0,tab).split(' '),file=entry.slice(tab+1);
  if(belongs(file,scope))index.push(stage==='0'?objectInput(ctx,mode,oid,file):{path:file,unmerged:stage});
 }
 const result=new Set();for(const actual of [work,index]){
  const a=new Map(actual.map(x=>[x.path,x])),b=new Map(expected.map(x=>[x.path,x]));
  for(const name of new Set([...a.keys(),...b.keys()]))if(!equal(a.get(name),b.get(name)))result.add(name);
 }return [...result].sort();
}
function changes(root,from){
 const parts=git(root,'diff','--name-status','--no-renames','-z',from,'HEAD','--').split('\0'),result=[];
 for(let i=0;i<parts.length-1;i+=2)result.push({status:parts[i],path:parts[i+1]});
 for(const f of git(root,'diff','--name-only','-z','HEAD','--').split('\0').filter(Boolean))if(!result.some(x=>x.path===f))result.push({status:'local',path:f});
 for(const f of git(root,'ls-files','--others','-z','--exclude-standard').split('\0').filter(Boolean))result.push({status:'untracked',path:f});
 return result.sort((a,b)=>a.path.localeCompare(b.path));
}
function selection(ctx,opts={}){
 const candidate=git(ctx.root,'rev-parse','HEAD').trim(),base=opts.base?git(ctx.root,'rev-parse',`${opts.base}^{commit}`).trim():candidate,mergeBase=git(ctx.root,'merge-base',base,candidate).trim();
 const rules=ctx.exclusions.split(/\r?\n/),ig=ignore().add(rules),changed=changes(ctx.root,mergeBase),selected=new Set(),reasons=[];
 for(const file of dirty(ctx,Object.keys(ctx.policy.suites),candidate))if(!changed.some(x=>x.path===file))changed.push({status:'local',path:file});
 changed.sort((a,b)=>a.path.localeCompare(b.path));
 for(const change of changed){const f=change.path,suites=Object.keys(ctx.policy.suites).filter(s=>belongs(f,[...ctx.policy.shared,...ctx.policy.suites[s].scope]));
  const excluded=!opts.all&&ig.ignores(f);let exclusion=null;
  if(excluded){for(let i=rules.length-1;i>=0;i--)if(rules[i]&& !rules[i].startsWith('#')&&ignore().add(rules[i]).ignores(f)){exclusion={rule:rules[i],location:`.testignore:${i+1}`};break;}}
  if(excluded&&suites.length)throw Error(`Exclusion conflicts with declared dependency: ${f}`);
  if(!opts.all&&!excluded&&!suites.length)throw Error(`Unmapped changed file: ${f}; add reviewed mapping or exclusion`);
  for(const s of suites)selected.add(s);
  const matches=suites.map(s=>({suite:s,rules:[...ctx.policy.shared.map((prefix,i)=>({prefix,location:'policy/apxtest.json#/shared/'+i})),...ctx.policy.suites[s].scope.map((prefix,i)=>({prefix,location:'policy/apxtest.json#/suites/'+s+'/scope/'+i}))].filter(r=>belongs(f,[r.prefix]))}));
  reasons.push({...change,suites,matches,rule:suites.length?'policy/apxtest.json suites.*.scope/shared':null,exclusion});
 }
 let partial=false,explicit=null;
 if(opts.all)for(const s of Object.keys(ctx.policy.suites))selected.add(s);
 if(opts.suite||opts.test){explicit=opts.suite||opts.test;const matches=Object.keys(ctx.policy.suites).filter(s=>explicit.toUpperCase().startsWith(ctx.policy.suites[s].logicalSchema.toUpperCase()+':')||explicit.toUpperCase().startsWith(ctx.policy.suites[s].logicalSchema.toUpperCase()+'.'));
  if(matches.length!==1)throw Error('Unknown explicit native selector');selected.clear();selected.add(matches[0]);partial=explicit.toLowerCase()!==ctx.policy.suites[matches[0]].selector.toLowerCase();}
 const suites=[...selected].sort();return {candidate,base,mergeBase,changed:reasons,suites,explicit,partial,all:!!opts.all,inputs:snapshot(ctx,suites),dirty:dirty(ctx,suites),note:'Configured mappings do not prove assertion adequacy. Explain does not query installed tests.'};
}
function report(xml){if(/<!DOCTYPE|<!ENTITY/i.test(xml))throw Error('DTD/entities refused');if(XMLValidator.validate(xml)!==true)throw Error('Malformed native JUnit report');const doc=new XMLParser({ignoreAttributes:false,attributeNamePrefix:'@_',isArray:n=>['testsuite','testcase','failure','error','skipped'].includes(n)}).parse(xml);
 const tests=[];function walk(o){if(!o||typeof o!=='object')return;if(Array.isArray(o)){o.forEach(walk);return;}if(o.testcase)for(const t of o.testcase)tests.push({class:t['@_classname'],name:t['@_name'],failed:!!t.failure,error:!!t.error,disabled:!!t.skipped});for(const [k,v]of Object.entries(o))if(k!=='testcase')walk(v);}walk(doc);
 if(!tests.length)throw Error('Required run has zero native tests');return tests;}
function verify(evidence,opts={}){
 const e=read(evidence),ctx=context(opts.root||process.cwd(),opts.policyRevision),reasons=[],requireSuites=opts.required||[...(e.selection?.all?Object.keys(ctx.policy.suites):(e.selection?.suites||[]))],reject=x=>reasons.push(x);
 if(e.selection?.base&&!opts.required){try{requireSuites.splice(0,requireSuites.length,...new Set([...requireSuites,...selection(ctx,{base:e.selection.base}).suites]));}catch(err){reject('Current selection: '+err.message);}}
 if(!equal(e.runner,runnerSnapshot())||!equal(e.runner,e.runnerAfter))reject('Actual runner inputs changed or runner freshness unverified');
 if(!require('./version.cjs').verify(e))reject('Executing apxTest version or package identity missing/mismatched');
 if(e.format!==1)reject('Unsupported or missing evidence format');
 if(e.policy?.revision!==ctx.revision||e.policy?.sha256!==ctx.policyHash)reject('Approved policy identity mismatch');
 if(!e.selection?.suites?.length)reject('No required suites executed');
 if(!equal(e.inputs,snapshot(ctx,e.selection?.suites||[])))reject('Relevant input paths/modes/contents changed; rerun apxTest run --all');
 try{if(!/^[a-f0-9]{40}$/.test(e.selection?.candidate||'')||!equal(e.inputs,committedSnapshot(ctx,e.selection.suites,e.selection.candidate)))reject('Recorded inputs do not match the recorded committed source');}catch{reject('Recorded committed source unavailable or invalid');}
 if(dirty(ctx,e.selection?.suites||[]).length)reject('Relevant staged, unstaged or untracked inputs prevent committed-source acceptance');
 if(!e.freshness||!equal(e.inputs,e.afterInputs))reject('Relevant inputs changed during execution');
 if(!e.artifacts?.['execution.log'])reject('Execution log digest missing');else try{if(hash(fs.readFileSync(path.join(path.dirname(evidence),'execution.log')))!==e.artifacts['execution.log'])reject('Execution log digest mismatch');}catch{reject('Execution log missing');}
 if(e.cleanup!==true)reject('Cleanup incomplete');if(e.databaseMatch!==true)reject('Database/source match unverified');if(e.exitStatus!==0)reject('Native execution failed');
 for(const [tool,allowed] of Object.entries(ctx.policy.supportedTools||{}))if(!allowed.includes(e.tools?.[tool]))reject('Unsupported or missing actual tool version: '+tool);
 if(!e.runId||!e.started||!e.finished||!e.environment||!e.tools)reject('Incomplete execution metadata');
 for(const s of requireSuites){const cfg=ctx.policy.suites[s],r=e.results?.[s];
  if(!r){reject(`Missing required suite ${s}`);continue;}
  if(e.selection.partial)reject(`Partial native selector cannot satisfy required suite ${s}`);
  try{const p=path.resolve(path.dirname(evidence),r.report);if(path.dirname(p)!==path.dirname(path.resolve(evidence)))throw Error('Report escapes evidence directory');
   const xml=fs.readFileSync(p,'utf8');if(hash(xml)!==r.sha256)throw Error('Report digest mismatch');const tests=report(xml),discovered=r.discovered;
   const counts={tests:tests.length,failures:tests.filter(t=>t.failed).length,errors:tests.filter(t=>t.error).length,disabled:tests.filter(t=>t.disabled).length};if(!equal(r.counts,counts))throw Error('Native result counts mismatch');
   if(!Array.isArray(discovered)||!discovered.length)throw Error('Missing native discovered inventory');
   const keys=tests.map(t=>(t.class+'.'+t.name).toLowerCase()).sort(),expected=discovered.map(x=>(x.reportId||x.id).toLowerCase()).sort();
   if(!equal(keys,expected))throw Error('Discovered/executed inventory mismatch');
   if(tests.some(t=>t.failed||t.error||t.disabled)||discovered.some(t=>t.disabled))throw Error('Failed, errored or disabled native tests');
   const actual=r.discovered.map(x=>x.logical.toLowerCase());for(const id of cfg.inventory)if(!actual.includes(id.toLowerCase()))throw Error('Approved inventory reduced: '+id);
  }catch(err){reject(`${s}: ${err.message}`);}
 }
 let assurance='local developer feedback';
 if(opts.enforce){
  try{assurance=require('./auth.cjs').authenticate(evidence,e,ctx,opts);}catch(err){reject('Authenticity: '+err.message);}
 }

 return {accepted:reasons.length===0,assurance,reasons,rerun:'apxTest run --all --out <external-output-directory>'};
}
module.exports={runnerSnapshot,hash,exec,git,read,equal,context,belongs,files,snapshot,committedSnapshot,dirty,selection,report,verify};
