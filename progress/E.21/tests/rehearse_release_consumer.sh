#!/usr/bin/env bash
set -euo pipefail
E21_RELEASE_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e21-release-consumer.XXXXXXXX")
git clone --quiet https://github.com/rstyczynski/APEX_CICD_E.21.git "$E21_RELEASE_WORK/candidate"
git -C "$E21_RELEASE_WORK/candidate" fetch origin refs/tags/e21-evidence-release-d6db4fad
git -C "$E21_RELEASE_WORK/candidate" switch --detach d6db4fad3de56e0a9b0eee2891dbb738e5a77983
export APXTEST_ROOT="$E21_RELEASE_WORK/candidate"
export APXTEST_POLICY_COMMIT=02f944c84562abd83023b600605015e2bcfaa91a
export APXTEST_TRUST="$E21_PROGRESS_ROOT/progress/E.21/tests/membership-trust.json"
export APXTEST_EXPECTED_ORIGIN='{
 "repository":"rstyczynski/APEX_CICD_E.21",
 "workflow":".github/workflows/testing.yml",
 "controller":"02f944c84562abd83023b600605015e2bcfaa91a",
 "run":"46745491877",
 "candidate":"d6db4fad3de56e0a9b0eee2891dbb738e5a77983",
 "workflowSha":"02f944c84562abd83023b600605015e2bcfaa91a"
}'
node "$E21_CORRECTION_WORK/candidate/bin/apxTest.cjs" verify \
  --evidence "$E21_PROGRESS_ROOT/progress/E.21/tests/membership-release-authenticated/evidence.json" \
  --enforce --required e5,e6
