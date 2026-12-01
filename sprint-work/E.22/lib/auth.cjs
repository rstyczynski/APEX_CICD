'use strict';
// GitHub/Sigstore validates cryptography and OIDC identity. This adapter adds project policy.
const fs=require('node:fs');
function authenticate(file,e,ctx,opts){
 const {read,exec,git}=require('./core.cjs'),trust=read(opts.trust||process.env.APXTEST_TRUST),expected=opts.expectedOrigin;
 if(trust.backend!=='github-attestation'||!expected)throw Error('Independent GitHub attestation policy and expected origin required');
 for(const k of ['repository','workflow','controller','run','candidate','workflowSha'])if(!expected[k]||e.origin?.[k]!==expected[k])throw Error('Expected origin mismatch: '+k);
 if(expected.repository!==trust.repository||expected.workflow!==trust.workflow||expected.controller!==ctx.revision||!trust.controllers.includes(expected.controller))throw Error('Unapproved runner/workflow controller');
 if(expected.candidate!==e.selection.candidate||!/^\d+$/.test(expected.run)||!/^\w{40}$/.test(expected.workflowSha))throw Error('Invalid candidate/run/workflow identity');
 const workflowBlob=git(process.env.APXTEST_POLICY_REPO||ctx.root,'rev-parse',expected.workflowSha+':'+trust.workflow).trim();
 if(!trust.workflowBlobs.includes(workflowBlob))throw Error('Workflow definition is not independently approved');
 const bundle=file+'.sigstore.json';if(!fs.existsSync(bundle))throw Error('Native attestation bundle missing');
 const output=exec(trust.ghCommand||'gh',['attestation','verify',file,'--bundle',bundle,'--repo',trust.repository,'--signer-workflow',trust.repository+'/'+trust.workflow,'--signer-digest',expected.workflowSha,'--deny-self-hosted-runners','--format','json']);
 const verified=JSON.parse(output),prefix='https://github.com/'+trust.repository+'/actions/runs/'+expected.run+'/attempts/';
 const certificates=verified.map(v=>v.verificationResult?.signature?.certificate).filter(Boolean);
 if(!certificates.some(c=>c.runnerEnvironment==='github-hosted'&&c.buildSignerDigest===expected.workflowSha&&c.sourceRepositoryURI==='https://github.com/'+trust.repository&&c.buildSignerURI.startsWith('https://github.com/'+trust.repository+'/'+trust.workflow+'@')&&c.runInvocationURI.startsWith(prefix)))throw Error('Authenticated certificate run/workflow identity mismatch');
 // The predicate is workflow-controlled metadata. It is never used as an identity root.
 fs.writeFileSync(file+'.verification.json',JSON.stringify(verified,null,2)+'\n');
 return 'authenticated GitHub-hosted workflow evidence';
}
module.exports={authenticate};
