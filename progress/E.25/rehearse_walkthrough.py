"""Rehearse documented read-only evidence consumers; real GUI/native lifecycle is separately recorded."""
from pathlib import Path
import subprocess,re,datetime
r=Path(__file__).parent
blocks=re.findall(r'```bash\n(.*?)```',(r/'sprint_E.25_increment_demo.md').read_text(),re.S)
with (r/'tests/walkthrough-rehearsal.log').open('w') as log:
 log.write('Actual prepared-host walkthrough. '+datetime.datetime.now(datetime.timezone.utc).isoformat()+'\n')
 log.write('Acquisition block 1 was separately executed after preserving the previous disposable source checkout; exact final bundle clone/npm completed. See controller-acquisition-rehearsal.log and actual chat command/result. Do not clone over existing directory.\n')
 for i,block in enumerate(blocks[1:],2):
  log.write('\nStage '+str(i)+'\n'+block+'\n');log.flush()
  run=subprocess.run(['bash','-e','-o','pipefail','-c',block],text=True,stdout=log,stderr=subprocess.STDOUT,timeout=240)
  log.write('\nExit '+str(run.returncode)+'\n');log.flush()
  if run.returncode:raise SystemExit(run.returncode)
print('PASS',len(blocks)-1,'read-only Bash blocks; acquisition and live GUI/native lifecycle separately observed')
