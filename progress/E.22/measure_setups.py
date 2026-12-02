"""Supplement wall-time benchmark with actual repeated fixture setup counts."""
from pathlib import Path
import subprocess,json,re,collections,hashlib
r=Path(__file__).parent;root=r.parents[1];tool=root/'sprint-work/E.22/test';observer=r/'observe_setups.cjs'
all_files=['core.test.cjs','definitions.test.cjs','version.test.cjs'];receipts={}
for mode,groups in [('baseline',[all_files,all_files]),('partitioned',[['version.test.cjs'],['core.test.cjs','definitions.test.cjs']])]:
 counts=collections.Counter();cases=[]
 for i,group in enumerate(groups,1):
  p=subprocess.run(['node','--require',str(observer.resolve()),'--test','--test-reporter=tap',*[str(tool/x) for x in group]],cwd=root,text=True,capture_output=True)
  (r/f'tests/setup-count-{mode}-{i}.log').write_text(p.stdout+p.stderr);assert p.returncode==0,p.stderr
  for match in re.findall(r'E22_FIXTURE_SETUPS (\{[^\n]*\})',p.stdout):counts.update(json.loads(match))
  cases+=re.findall(r'^ok \d+ - (.+)$',p.stdout,re.M)
 receipts[mode]={'directories':dict(counts),'totalDirectories':sum(counts.values()),'cases':len(cases),'unique':sorted(set(cases))}
assert receipts['baseline']['unique']==receipts['partitioned']['unique']
assert receipts['baseline']['totalDirectories']==2*receipts['partitioned']['totalDirectories']
(r/'tests/setup-counts.json').write_text(json.dumps({'method':'actual fs.mkdtempSync observer, same assertions and setup semantics in both workloads','counts':receipts,'directorySetupsRemoved':receipts['baseline']['totalDirectories']-receipts['partitioned']['totalDirectories'],'scope':'test fixture directories only; no Oracle/framework or Node process setup saving claimed'},indent=2)+'\n')
print('PASS actual fixture directory setups:',receipts['baseline']['totalDirectories'],'to',receipts['partitioned']['totalDirectories'])
