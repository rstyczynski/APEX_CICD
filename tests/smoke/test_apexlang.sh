test_apexlang_source() {
  node --check progress/E.24/validation-source/qualification/native-selection.test.cjs
  node --check progress/E.24/validation-source/support/checks.cjs
  node --check progress/E.24/validation-source/support/checks.test.cjs
  python3 -m py_compile progress/E.24/native_sqlcl.py progress/E.24/prepare_owner.py progress/E.24/prepare_target.py progress/E.24/build_gallery.py
  actionlint progress/E.24/validation-source/.github/workflows/native.yml
}

test_apexlang_active_source() {
  local controller
  controller=$(node tests/apexlang_source.cjs)
  actionlint "$controller/.github/workflows/testing.yml"
  node --check "$controller/platform/prepared-e24.cjs"
  node --check tests/apexlang_real.cjs
  node --check tests/apexlang_source.cjs
  python3 - <<'PY'
import json,os,subprocess
from pathlib import Path
r=Path.cwd();env=os.environ|{'JAVA_HOME':str(r/'.local-apex/tools/jdk-21.0.12.1+1/Contents/Home')}
actual=subprocess.check_output([str(r/'.local-apex/tools/sqlcl-26.3.2.330.1443/sqlcl/bin/sql'),'-version'],env=env,text=True).strip()
assert actual=='SQLcl: Release 26.3.2.0 Production Build: 26.3.2.330.1443',actual
print(actual)
PY
}
