#!/usr/bin/env bash
set -eu
cd "$(git rev-parse --show-toplevel)"
code progress/E.22/sprint_E.22_regression_audit.md
code progress/E.22/sprint_E.22_design.md
bash tests/run.sh --unit --new-only progress/E.22/new_tests.manifest --list
bash tests/run.sh --unit --component e22_validation --list
set +e
E22_BAD_MANIFEST="$(mktemp)"
printf '%s\n' 'unit:test_apxtest.sh:test_apxtest_version_contract' 'unit:../../bad.sh:test_bad' > "$E22_BAD_MANIFEST"
bash tests/run.sh --unit --new-only "$E22_BAD_MANIFEST"
E22_REFUSAL=$?
set -e
test "$E22_REFUSAL" = 2
E22_WORK="$(mktemp -d)"
git clone --quiet https://github.com/rstyczynski/APEX_CICD_E.22.git "$E22_WORK/candidate"
git -C "$E22_WORK/candidate" checkout --quiet b9aa266eb008a998a0cbf04a901552136d969368
(cd "$E22_WORK/candidate" && npm ci --ignore-scripts --cache "${TMPDIR:-/tmp}/e22-npm-cache")
node "$E22_WORK/candidate/bin/apxTest.cjs" --version

export APXTEST_ROOT="$E22_WORK/candidate"
export APXTEST_POLICY_COMMIT=b9aa266eb008a998a0cbf04a901552136d969368
export APXTEST_ADMIN_COMMAND='["podman","--connection","apex-cicd","exec","-i","--user","oracle","apex-db","bash","-lc","sqlplus -s / as sysdba"]'
node "$E22_WORK/candidate/bin/apxTest.cjs" run --all --out "$E22_WORK/native"
node "$E22_WORK/candidate/bin/apxTest.cjs" verify --evidence "$E22_WORK/native/evidence.json"
node -e 'const e=require(process.argv[1]); console.log("Executing apxTest",e.tools.apxTest,"package",e.apxTest.manifestSha256); for(const [s,r] of Object.entries(e.results))console.log(s,r.counts); console.log("source stable",e.freshness,"database match",e.databaseMatch,"cleanup",e.cleanup)' "$E22_WORK/native/evidence.json"
printf "E22_DEMO_WORK=%s\n" "$E22_WORK"
