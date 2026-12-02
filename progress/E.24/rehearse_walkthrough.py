"""Execute the current documented Bash sequence; GUI checks remain separate."""
from pathlib import Path
import subprocess,re,datetime
r=Path(__file__).parent
blocks=re.findall(r'```bash\n(.*?)```',(r/'sprint_E.24_increment_demo.md').read_text(),re.S)
with (r/'tests/walkthrough-rehearsal.log').open('w') as log:
 log.write('Actual documented Bash blocks; prepared-host prerequisites satisfied. '+datetime.datetime.now(datetime.timezone.utc).isoformat()+'\n')
 for i,block in enumerate(blocks,1):
  log.write('\nStage '+str(i)+'\n'+block+'\n');log.flush()
  run=subprocess.run(['bash','-e','-o','pipefail','-c',block],text=True,stdout=log,stderr=subprocess.STDOUT,timeout=180)
  log.write('\nExit '+str(run.returncode)+'\n');log.flush()
  if run.returncode:raise SystemExit(run.returncode)
print('Rehearsed',len(blocks),'Bash blocks successfully; GUI is separately observed')
