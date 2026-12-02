test_replay_source() {
  actionlint .local-apex/e25-approved-controller/.github/workflows/testing.yml &&
  node --check tests/apexlang_replay.cjs &&
  python3 -m py_compile progress/E.25/native_sqlcl.py progress/E.25/build_gallery.py &&
  python3 - <<'PY'
import json,subprocess,os,hashlib
from pathlib import Path
r=Path.cwd();ctrl=r/'.local-apex/e25-approved-controller';m=json.loads((r/'progress/E.25/tests/executions.json').read_text());assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ctrl,text=True).strip()==m['controller']
p=json.loads((ctrl/'qualification/e25-provenance.json').read_text())
for name,digest in p['unchangedSharedFiles'].items():assert hashlib.sha256((ctrl/name).read_bytes()).hexdigest()==digest
runtime=r/'.local-apex/tools/sqlcl-26.3.2.330.1443/sqlcl/bin/sql';actual=subprocess.check_output([str(runtime),'-version'],env=os.environ|{'JAVA_HOME':str(r/'.local-apex/tools/jdk-21.0.12.1+1/Contents/Home')},text=True).strip();assert actual=='SQLcl: Release 26.3.2.0 Production Build: 26.3.2.330.1443';assert json.loads((ctrl/'.dbtools/project.config.json').read_text())['sqlcl']['version']=='26.3.2.0'
print('PASS immutable shared controller/workflow and actual compatible SQLcl release/build')
PY
}
