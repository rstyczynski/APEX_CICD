test_apxtest_source() (
  set -euo pipefail
  node --check sprint-work/E.21/lib/core.cjs
  node --check sprint-work/E.21/lib/oracle.cjs
  node --check sprint-work/E.21/bin/apxTest.cjs
  node --check sprint-work/E.21/action/index.cjs
  node sprint-work/E.21/bin/apxTest.cjs --help
  rg -q 'uses: ./controller/action' sprint-work/E.21/.github/workflows/testing.yml
  rg -q 'ut_runner.get_suites_info' sprint-work/E.21/lib/oracle.cjs
)

test_apxtest_current_source() (
  node --check sprint-work/E.22/lib/core.cjs
  node --check sprint-work/E.22/bin/apxTest.cjs
  node --check sprint-work/E.22/lib/version.cjs
  node sprint-work/E.22/bin/apxTest.cjs --version
  bash -n tests/run.sh
  python3 -m py_compile tests/validation_manifest.py
  actionlint sprint-work/E.22/.github/workflows/*.yml
)
