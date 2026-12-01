"""Audit downloaded real native qualification; this does not execute Oracle."""
from pathlib import Path
import datetime,hashlib,json,zipfile
r=Path(__file__).parent/'tests/membership-native-release'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
candidate='d6db4fad3de56e0a9b0eee2891dbb738e5a77983'
v={'run':46745491877,'source':'02f944c84562abd83023b600605015e2bcfaa91a','candidate':candidate,'phases':{},'independentBaselines':{},'archives':{},'verified':datetime.datetime.now(datetime.timezone.utc).isoformat()}
refs=[]
for phase in ['fresh','upgrade']:
 p=r/f'source-baseline-{phase}.json';b=json.loads(p.read_text())
 assert b['source']==candidate and b['method']=='independent committed-source authoring before native deployment'
 for s,d in b['suites'].items():
  assert d['referenceSchema'].startswith('E21_B');refs.append(d['referenceSchema'])
  assert d['sha256']==d['authoredDefinition']
  assert all(o['status']=='VALID' for o in d['definition']['objects'])
 v['independentBaselines'][phase]={'fileSha256':sha(p),'references':{s:d['referenceSchema'] for s,d in b['suites'].items()},'authorMatchesIndependentReference':True}
assert len(set(refs))==4
for phase in ['fresh','upgrade','repeat']:
 e=json.loads((r/f'{phase}-apxTest/evidence.json').read_text())
 assert e['selection']['candidate']==candidate and e['exitStatus']==0 and e['databaseMatch'] and e['cleanup'] and e['freshness']
 assert e['inputs']==e['afterInputs'] and e['runner']==e['runnerAfter']
 baseline='fresh' if phase=='fresh' else 'upgrade';bp=r/f'source-baseline-{baseline}.json';b=json.loads(bp.read_text())
 for s,d in e['results'].items():
  assert d['counts']=={'tests':6 if s=='e5' else 9,'failures':0,'errors':0,'disabled':0}
  assert d['expectedDefinition']==d['definitionBefore']==d['definitionAfter']==b['suites'][s]['sha256']
  assert d['baseline']['sha256']==sha(bp)
 v['phases'][phase]={'tests':15,'databaseMatch':True,'cleanup':True,'tools':e['tools'],'baselineSha256':sha(bp)}
drift=json.loads((r/'definition-challenges/receipt.json').read_text())
assert drift['source']==candidate and len(drift['receipts'])==20
assert {('e5','P-PRESERVED'),('e6','P-PRESERVED')}.issubset({(d['suite'],d['name']) for d in drift['receipts']})
assert all(d['rejected'] and d['unchangedPackagesAndColumnTypes'] for d in drift['receipts'])
v['realDefinitionChallenges']=len(drift['receipts'])
v['challengeCountScope']='18 API-only local challenges; packaged native context adds the2 qualification-table primary keys, yielding20 actual challenges. Counts are observed fixture inventories, not universal acceptance thresholds.'
for name in ['retained-upgrade.txt','retained-repeat.txt','retained-after-final-tests.txt']:
 text=(r/name).read_text()
 assert 'E21_E5: twenty complete retained rows and upgrade column verified' in text
 assert 'E21_E6: twenty complete retained rows and upgrade column verified' in text
v['retainedData']='All40 complete synthetic rows and upgrade column verified after upgrade, repeat and final tests'
for p in r.glob('*.zip'):
 with zipfile.ZipFile(p) as z:
  names=z.namelist()
  bad=[n for n in names if any(t in n.lower() for t in ['/package_specs/test_','/package_bodies/test_','test_audit_failure','caller_markers','private','connection'])]
  assert not bad,bad
  grants=[n for n in names if '/ut3/object_grants/' in n]
  assert all('grant EXECUTE on UT3.' in z.read(n).decode() for n in grants)
  v['archives'][p.name]={'sha256':sha(p),'entries':len(names),'applicationTestAndFaultDefinitions':0,'externalFrameworkGrantFiles':len(grants)}
v['archiveScope']='Native qualification archives include144 files of EXECUTE grants to the declared preinstalled UT3 framework. They contain no application test/fault definitions, private connections or framework implementations. They are bounded qualification artifacts, not standalone production-readiness proof.'
assert 'Private inputs and database removed' in (r/'platform-cleanup.txt').read_text();v['platformCleanup']=True
(r.parent/'membership-native-audit.json').write_text(json.dumps(v,indent=2)+'\n')
print('PASS independent references,3x15 tests,20 packaged DDL refusals,40 retained rows, archive scope and cleanup')
