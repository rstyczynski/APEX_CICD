"""Bounded credential-shaped text scan; visual privacy inspection remains separate."""
from pathlib import Path
import datetime,json,re
r=Path(__file__).parent
patterns={'signedArtifactQuery':r'[?&]sig=[A-Za-z0-9%_+/.=-]{15,}','githubCredential':r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b','ephemeralOraclePassword':r'\bAa1_[a-f0-9]{40}\b','privateKeyBlock':r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----\s+[A-Za-z0-9+/=\r\n]{80,}'}
found=[];count=0
for p in r.rglob('*'):
 if not p.is_file() or p.is_symlink() or '__pycache__' in p.parts:continue
 try:text=p.read_text()
 except (UnicodeError,OSError):continue
 count+=1
 for name,pattern in patterns.items():
  if re.search(pattern,text):found.append({'path':str(p.relative_to(r)),'kind':name})
v={'scannedTextFiles':count,'matches':found,'patterns':list(patterns),'claimBoundary':'Credential-shaped token/private-key scan; not a universal sensitive-data detector. Native UI context redactions and visual inspection are separate.','verified':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(r/'tests/directory-credential-audit.json').write_text(json.dumps(v,indent=2)+'\n');print('PASS' if not found else 'FAIL',count,'text files;',len(found),'credential-shaped matches');raise SystemExit(bool(found))
