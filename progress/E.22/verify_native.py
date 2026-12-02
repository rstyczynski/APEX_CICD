"""Read retained E.22 native receipts; no claim to rerun their actual targets."""
from pathlib import Path
import hashlib,json,xml.etree.ElementTree as ET
r=Path(__file__).parent;d=r/'tests/hosted-native/native-qualification-46767609854';n=json.loads((r/'tests/native-run.json').read_text());source='b9aa266eb008a998a0cbf04a901552136d969368'
assert n['status']=='completed' and n['conclusion']=='success' and n['headSha']==source
job=n['jobs'][0];assert job['conclusion']=='success';steps={s['name']:s['conclusion'] for s in job['steps']}
required=['Install qualified checksum pinned SQLcl','Export initial API source natively','Developer apxTest before native staging','Stage initial native changes','Verify initial native project','Package initial release natively','Challenge definitions against frozen independent source baseline','Execute full apxTest against native fresh installation','Deploy packaged native upgrade','Execute full apxTest against native upgraded target','Repeat identical native package safely','Execute full apxTest after native repeat','Remove private inputs and disposable database']
for name in required:assert steps.get(name)=='success',name
assert 'Release 25.4.1.0 Production Build: 25.4.1.022.0618' in (d/'tool.txt').read_text()
pkg=hashlib.sha256(Path('sprint-work/E.22/package.json').read_bytes()).hexdigest();phases=[]
for phase in ['fresh','upgrade','repeat']:
 folder=d/(phase+'-apxTest');e=json.loads((folder/'evidence.json').read_text());assert e['tools']['apxTest']=='0.2.1' and e['apxTest']['manifestSha256']==pkg
 assert e['freshness'] and e['cleanup'] and e['databaseMatch'] and e['exitStatus']==0
 assert e['runner']==e['runnerAfter'] and e['inputs']==e['afterInputs'];assert e['selection']['candidate']==source;assert e['environment']['qualification']==phase
 assert all(v['baseline']['source']==source for v in e['results'].values())
 counts={}
 for suite,count in [('e5',6),('e6',9)]:
  x=e['results'][suite];f=folder/x['report'];assert hashlib.sha256(f.read_bytes()).hexdigest()==x['sha256'];tree=ET.parse(f);tests=tree.findall('.//testcase');assert len(tests)==count
  assert not any(t.findall('./failure')+t.findall('./error')+t.findall('./skipped') for t in tests);assert len(x['discovered'])==count;counts[suite]=count
 phases.append({'phase':phase,'tests':counts,'source':e['selection']['candidate'],'tool':'0.2.1','sourceAndRunnerStable':True,'cleanup':True})
for num,version in [(1,'1.0.0'),(2,'1.1.0')]:
 expected=(d/f'archive-{num}.sha256').read_text().split()[0];assert hashlib.sha256((d/f'apxtest-{version}.zip').read_bytes()).hexdigest()==expected
c=json.loads((d/'definition-challenges/receipt.json').read_text());assert len(c['receipts'])==20 and all(x['rejected'] and x['unchangedPackagesAndColumnTypes'] for x in c['receipts'])
t=(d/'retained-after-final-tests.txt').read_text();assert 'E21_E5: twenty complete retained rows' in t and 'E21_E6: twenty complete retained rows' in t
assert 'Private inputs and database removed' in (d/'platform-cleanup.txt').read_text()
(r/'tests/native-verified.json').write_text(json.dumps({'run':46767609854,'workflowSource':source,'url':n['url'],'requiredSteps':required,'phases':phases,'nativeDefinitionChallenges':20,'retainedRows':40,'archiveHashesVerified':True,'cleanup':True,'method':'actual GitHub run metadata and original downloaded artifact assertions; not new target execution'},indent=2)+'\n')
print('PASS native E.22: three15-test phases,20 DDL refusals,40 retained rows, archive hashes, qualified tool and cleanup')
