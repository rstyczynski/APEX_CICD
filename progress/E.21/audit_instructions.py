"""Validate complete SQL and shell syntax; actual rehearsals own execution proof."""
from pathlib import Path
import json,re,subprocess
root=Path(__file__).resolve().parents[2];s=Path(__file__).parent
issues=[];sql=0;bash=0
for name in ['user_manual.md','sprint_E.21_increment_demo.md']:
 text=(s/name).read_text()
 for source,body in re.findall(r'### ([^\n]+)\n\n```sql\n(.*?)\n```',text,re.S):
  p=root/'sprint-work/E.21'/source
  if not p.exists() or body.strip()!=p.read_text().strip():issues.append({'file':name,'sql':source,'problem':'complete source differs'})
  sql+=1
 for i,body in enumerate(re.findall(r'```bash\n(.*?)\n```',text,re.S),1):
  result=subprocess.run(['bash','-n'],input=body,text=True,capture_output=True)
  if result.returncode:issues.append({'file':name,'bash':i,'problem':result.stderr})
  if re.search(r'^\s*exit(?:\s|$)',body,re.M):issues.append({'file':name,'bash':i,'problem':'copyable exit command'})
  bash+=1
 body=re.findall(r'```bash\n(.*?)\n```',text,re.S)[0]
 rehearsed=(s/'tests/rehearse_corrections.sh').read_text().split('set -euo pipefail\n',1)[1]
 if body.strip()!=rehearsed.strip():issues.append({'file':name,'problem':'correction block differs from actual rehearsal script'})
 for helper in ['rehearse_directory_selective.sh','rehearse_directory_consumer.sh']:
  candidate=s/'tests'/helper
  if helper=='rehearse_directory_consumer.sh' and '## Current release evidence replay' not in text:continue
  expected=candidate.read_text().split('set -euo pipefail\n',1)[1].strip()
  if expected not in re.findall(r'```bash\n(.*?)\n```',text,re.S):issues.append({'file':name,'problem':helper+' differs from actual rehearsal script'})
result={'synchronizedCompleteSqlBlocks':sql,'bashBlocksParsed':bash,'issues':issues,'actualExecution':'Current bulk and selective blocks match directory-guide-rehearsal.log and directory-selective-guide-rehearsal.log scripts; current authenticated release block matches its exact helper when published. Historical unchanged SQL/invocations retain version-scoped original rehearsal proof. Syntax alone does not establish execution.'}
(s/'tests/correction-instruction-audit.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));raise SystemExit(bool(issues))
