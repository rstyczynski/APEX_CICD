test_apxtest_real() (
  set -euo pipefail
  node sprint-work/E.21/test/real.cjs
  node tests/apxtest_hosted.cjs
)
