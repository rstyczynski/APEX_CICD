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
