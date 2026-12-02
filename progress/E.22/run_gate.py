"""Execute one already-designed gate; no selection or pipeline sequencing."""
from pathlib import Path
import datetime,subprocess,sys,time,json
root=Path(__file__).resolve().parents[2];name=sys.argv[1];args=sys.argv[2:];stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d_%H%M%S');log=root/'progress/E.22'/f'test_run_{name}_{stamp}.log'
start=time.monotonic()
with log.open('w') as f:
 f.write('Command: bash tests/run.sh '+' '.join(args)+'\n');f.flush();r=subprocess.run(['bash','tests/run.sh',*args],cwd=root,stdout=f,stderr=subprocess.STDOUT)
receipt={'gate':name,'args':args,'log':str(log.relative_to(root)),'exit':r.returncode,'seconds':time.monotonic()-start,'finished':datetime.datetime.now(datetime.timezone.utc).isoformat()};(log.with_suffix('.json')).write_text(json.dumps(receipt,indent=2)+'\n');print(receipt['log'],r.returncode,round(receipt['seconds'],3));sys.exit(r.returncode)
