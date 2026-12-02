"""Equal real contract workloads: repeated aggregate versus disjoint new/existing tests."""
import datetime,hashlib,json,os,platform,re,statistics,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'progress/E.22/tests'/('benchmark-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'));OUT.mkdir(parents=True)
TOOL=ROOT/'sprint-work/E.22'
files=['core.test.cjs','definitions.test.cjs','version.test.cjs']
def source():return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['lib','bin','test'] for p in (TOOL/folder).rglob('*') if p.is_file()}|{n:hashlib.sha256((TOOL/n).read_bytes()).hexdigest() for n in ['package.json','package-lock.json']}
before=source();samples=[]
def run(label,selected):
 start=time.perf_counter();r=subprocess.run(['node','--test','--test-reporter=tap',*[str(TOOL/'test'/s) for s in selected]],cwd=ROOT,text=True,capture_output=True)
 elapsed=time.perf_counter()-start;(OUT/(label+'.log')).write_text(r.stdout+r.stderr)
 assert r.returncode==0,r.stdout+r.stderr
 # Full passing test names retain unique comparison identifiers; duration is independent.
 ids=re.findall(r'^ok \d+ - (.+)$',r.stdout,re.M);assert ids and len(ids)==len(set(ids)),ids
 return dict(seconds=elapsed,processSetups=1,assertionCases=len(ids),ids=ids,log=label+'.log')
for i in range(3):
 pair={}
 # Alternate order to limit warm-cache/order bias. No timing threshold conceals correctness.
 for mode in (['baseline','partitioned'] if i%2==0 else ['partitioned','baseline']):
  selected=[files,files] if mode=='baseline' else [['version.test.cjs'],['core.test.cjs','definitions.test.cjs']]
  parts=[run(f'{i+1}-{mode}-{j+1}',s) for j,s in enumerate(selected)]
  pair[mode]=dict(seconds=sum(x['seconds'] for x in parts),assertionCases=sum(x['assertionCases'] for x in parts),processSetups=len(parts),unique=sorted({v for x in parts for v in x['ids']}),parts=parts)
 assert pair['baseline']['unique']==pair['partitioned']['unique']
 samples.append(pair)
 assert before==source(),'Executable source changed during paired benchmark'
base=statistics.median(p['baseline']['seconds'] for p in samples);new=statistics.median(p['partitioned']['seconds'] for p in samples)
receipt=dict(kind='actual Node contract workloads, no Oracle or sleeps',host=platform.platform(),node=subprocess.check_output(['node','--version'],text=True).strip(),source=before,samples=samples,baselineMedianSeconds=base,partitionedMedianSeconds=new,savedPercent=100*(base-new)/base,uniqueCoverage=len(samples[0]['baseline']['unique']),sourceUnchanged=True,limits='Three paired samples on one prepared host; Node process setup count unchanged at2; redundant suite fixture/test setup halves. No hosted/Oracle speedup inferred.')
(OUT/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');(ROOT/'progress/E.22/tests/benchmark-latest.txt').write_text(str(OUT.relative_to(ROOT))+'\n')
assert new<base,'No measured feedback saving; inspect actual workload receipts'
print(f'PASS equal {receipt["uniqueCoverage"]}-case union; median {base:.3f}s -> {new:.3f}s; {receipt["savedPercent"]:.1f}% less wall time; duplicate assertions removed, source stable; {OUT}')
