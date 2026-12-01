test_apxtest_contract() (
  set -euo pipefail
  npm test --prefix sprint-work/E.21
)

test_apxtest_version_contract() (
  node --test sprint-work/E.22/test/version.test.cjs
)
test_apxtest_current_contract() (
  node --test sprint-work/E.22/test/core.test.cjs sprint-work/E.22/test/definitions.test.cjs
)
