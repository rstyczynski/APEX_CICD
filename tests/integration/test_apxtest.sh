test_apxtest_real() (
  set -euo pipefail
  mkdir -p "${APXTEST_MATRIX_OUT:-/tmp/e21-matrix}"
  export APXTEST_MATRIX_OUT
  APXTEST_MATRIX_OUT=$(mktemp -d "${APXTEST_MATRIX_OUT:-/tmp/e21-matrix}/run-XXXXXXXX")
  printf 'Fresh apxTest matrix evidence: %s\n' "$APXTEST_MATRIX_OUT"
  APXTEST_ROOT="$APXTEST_FIXTURE_REPO" APXTEST_DRIFT_LOCAL=1 APXTEST_DRIFT_OUT="${APXTEST_MATRIX_OUT:-/tmp/e21-matrix}/definition-challenges" node sprint-work/E.21/test/definitions-real.cjs
  node sprint-work/E.21/test/real.cjs
  APXTEST_HOSTED_REVALIDATION_OUT="${APXTEST_MATRIX_OUT:-/tmp/e21-matrix}/hosted-revalidation.json" node tests/apxtest_hosted.cjs
)

test_apxtest_upgrade() (
  node tests/version_upgrade.cjs
)
test_apxtest_current_real() (
  node tests/apxtest_current_real.cjs
)
