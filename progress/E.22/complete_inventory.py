"""Refine original audit annotations without changing original registry/source identities."""
from pathlib import Path
import json
root=Path(__file__).parent;p=root/'tests/regression-inventory.json';rows=json.loads(p.read_text())
extra={
'apex_identity':('PBI-051/053 APEX import identity and unchanged-target refusal','real disposable Oracle/APEX, qualified SQLcl, native export','minutes','No identity/import helper change; current packaged qualification covers affected tool emitter only'),
'controls':('PBI-051 compatibility/drift rejection','owned legacy Oracle fixture, native SQLcl25.3 and synthetic release archives','minutes','Unchanged legacy controller; full replay remains available'),
'development':('PBI-051 single-author ownership and assembly','owned legacy Oracle/APEX/ORDS fixture, private ephemeral inputs','minutes plus fixture preparation','Unchanged application/controller; no claimed fixture reuse'),
'release':('PBI-051/053 complete release, additive upgrade and patch','owned Oracle/APEX/ORDS fixture, qualified25.3 legacy Git state','minutes plus fixture preparation','Unchanged legacy release code; affected current native tool qualified in E.22'),
'release_validation':('PBI-064 release qualification and failure/staleness integrity','offline contracts or disposable Oracle release lab','seconds/contracts to minutes/native','No release-validation engine change; exclude'),
'drift_review':('PBI-057/079 read-only drift classification','offline captured source/review fixtures','seconds','Unchanged drift engine; exclude'),
'lifecycle':('PBI-051 isolated inventory, onboarding, environment/cleanup boundaries','offline Python fixture contracts','seconds','No lifecycle policy or credential store change; private-regression boundary retained separately'),
'protection_outcome':('PBI-051/058 compatible/drift-specific diagnosis','offline captured output, no Oracle calls','seconds','No protection diagnostics change; exclude'),
'recovery_artifact':('PBI-052/064 immutable repair artifact integrity','offline archive fixtures','seconds','No repair artifact implementation change; exclude'),
'review_fixes':('E.1 review BUG2–7 provenance/release/config protections','offline fixture contracts','seconds','No legacy controller/config changes; exclude'),
'verification_loop':('PBI-060 explicit expected drift and repeat validation loop','offline shell or environment-specific loop prerequisites in linked source','seconds to minutes','No verification-loop code change; exclude')}
for row in rows:
 key=Path(row['source']).stem.removeprefix('test_')
 if key in extra:
  a=extra[key];row.update(requirementRisk=a[0],prerequisites=a[1],cost=a[2],disposition=a[3])
assert not any(r['requirementRisk'].startswith('Focused') for r in rows)
p.write_text(json.dumps(rows,indent=2)+'\n')
s=['\n## Optional and legacy registry refinement\n','The initial inventory already retained every entry and source digest. These annotations refine optional manifest groups without changing their original identities.\n']
for key,a in extra.items():s.append('### '+key+'\n\n'+a[0]+'. Prerequisites: '+a[1]+'. Cost class: '+a[2]+'. Disposition: '+a[3]+'.\n')
p=root/'sprint_E.22_regression_audit.md';p.write_text(p.read_text()+'\n'.join(s))
