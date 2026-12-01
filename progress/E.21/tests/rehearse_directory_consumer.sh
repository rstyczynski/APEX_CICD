#!/usr/bin/env bash
set -euo pipefail
E21_RELEASE_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e21-release-consumer.XXXXXXXX")
git clone --quiet https://github.com/rstyczynski/APEX_CICD_E.21.git "$E21_RELEASE_WORK/candidate"
git -C "$E21_RELEASE_WORK/candidate" fetch origin refs/tags/e21-evidence-release-5bc61d27
git -C "$E21_RELEASE_WORK/candidate" switch --detach 5bc61d27fbcd86c56b000db6ed609a5441b6d026
export APXTEST_ROOT="$E21_RELEASE_WORK/candidate"
export APXTEST_POLICY_COMMIT=e79a355e42352f3b9a98b3a161ba5ebd96b4388b
export APXTEST_TRUST="$E21_PROGRESS_ROOT/progress/E.21/tests/directory-trust.json"
export APXTEST_EXPECTED_ORIGIN='{
 "repository":"rstyczynski/APEX_CICD_E.21",
 "workflow":".github/workflows/testing.yml",
 "controller":"e79a355e42352f3b9a98b3a161ba5ebd96b4388b",
 "run":"46755497213",
 "candidate":"5bc61d27fbcd86c56b000db6ed609a5441b6d026",
 "workflowSha":"3ddf56dc5fdcaae364d2732b42a3db4d9150ff33"
}'
node "$E21_CORRECTION_WORK/candidate/bin/apxTest.cjs" verify \
  --evidence "$E21_PROGRESS_ROOT/progress/E.21/tests/directory-release-authenticated/evidence.json" \
  --enforce --required e5,e6
