"""One gate invocation with timestamped output and preservation of historical evidence."""
import datetime,hashlib,json,os,re,shutil,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parents[2];S=Path(__file__).parent
name=sys.argv[1];args=sys.argv[2:]
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d_%H%M%S');log=S/f'test_run_{name}_{stamp}.log'
# Existing tests write into historical evidence paths. Retain the new output in E.20
# and restore the exact pre-run bytes, including any pre-existing user changes.
preserve=('--integration' in args and '--new-only' not in args) or ('--unit' in args and '--new-only' not in args) or any('regression_e18.manifest' in a for a in args)
before={p:p.read_bytes() for p in (R/'progress').rglob('*') if p.is_file() and not p.is_symlink() and S not in p.parents and '.git' not in p.parts} if preserve else {}
with log.open('w') as stream:
 stream.write('Command: bash tests/run.sh '+' '.join(args)+'\n')
 for key in ['E16_RUN_ID','E17_RUN_ID','E18_RUN_IDS','E19_NATIVE_RUN','E19_MATRIX_RUN','E19_TIMING_RUN','HOSTED_ORACLE_REPO']:
  if key in os.environ:stream.write(key+'='+os.environ[key]+'\n')
 stream.flush()
 p=subprocess.Popen(['bash','tests/run.sh',*args],cwd=R,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
 for line in p.stdout:
  line=re.sub(r'([?&]sig=)[A-Za-z0-9%_+/.=-]+',r'\1[REDACTED signed artifact signature]',line)
  stream.write(line);stream.flush()
 result=p.wait();stream.write(f'\nGate process exit: {result}\n')
index=[];dest=S/'tests/regression-replay'/f'{name}-{stamp}'
for path in (list((R/'progress').rglob('*')) if preserve else []):
 if not path.is_file() or path.is_symlink() or S in path.parents or '.git' in path.parts:continue
 data=path.read_bytes()
 if path not in before or data!=before[path]:
  rel=path.relative_to(R);target=dest/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
  index.append({'original':str(rel),'retained':str(target.relative_to(S)),'sha256':hashlib.sha256(data).hexdigest(),'restored_previous':path in before})
  if path in before:path.write_bytes(before[path])
  else:path.unlink()
for path,data in before.items():
 if not path.exists():path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
if index:
 dest.mkdir(parents=True,exist_ok=True);(dest/'index.json').write_text(json.dumps(index,indent=2)+'\n')
 restored=all(p.exists() and p.read_bytes()==b for p,b in before.items())
 (dest/'restoration-receipt.txt').write_text(f'Historical files present before gate: {len(before)}\nGenerated/changed files retained under E.20: {len(index)}\nExact pre-run bytes restored: {restored}\n')
 if not restored:raise RuntimeError('historical evidence restoration failed')
print(f'{name}: exit {result}; log {log.relative_to(R)}; {len(index)} historical generated outputs retained/restored')
raise SystemExit(result)
