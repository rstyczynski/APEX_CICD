#!/usr/bin/env bash
set -euo pipefail
E21_SELECT_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e21-selective-guide.XXXXXXXX")
git clone --quiet https://github.com/rstyczynski/APEX_CICD_E.21.git "$E21_SELECT_WORK/candidate"
cd "$E21_SELECT_WORK/candidate"
E21_BASE=e79a355e42352f3b9a98b3a161ba5ebd96b4388b
git switch -c demo-e6 "$E21_BASE"
npm ci --ignore-scripts
export PATH="$PWD/bin:$PATH"
export APXTEST_ROOT="$PWD"
export APXTEST_POLICY_COMMIT="$E21_BASE"
export APXTEST_CONNECT=127.0.0.1:1521/FREEPDB1
export APXTEST_ADMIN_COMMAND='["podman","--connection","apex-cicd","exec","-i","apex-db","sqlplus","-s","/ as sysdba"]'
printf '\n-- Demonstration: E6-only committed input\n' >> fixtures/e6/api.sql
git add fixtures/e6/api.sql
git -c user.name='E21 demonstration' -c user.email=e21@example.invalid commit -m 'demo: E6-only committed input'
apxTest run --base "$E21_BASE" --explain
apxTest run --base "$E21_BASE" --out "$E21_SELECT_WORK/e6-selected"
apxTest verify --evidence "$E21_SELECT_WORK/e6-selected/evidence.json" --required e6
apxTest run --suite E6_TEST:e6.requests --out "$E21_SELECT_WORK/e6-suite"
apxTest run --suite E6_TEST.TEST_SECURE_GREETINGS --out "$E21_SELECT_WORK/e6-package"
apxTest run --test E6_TEST.TEST_SECURE_GREETINGS.creates_pair --out "$E21_SELECT_WORK/e6-single"
if apxTest verify --evidence "$E21_SELECT_WORK/e6-single/evidence.json" --required e6; then
  printf 'Unexpected acceptance of a single test as the required suite\n'
  false
else
  printf 'Observed required partial-scope refusal\n'
fi
git switch -c demo-e5 "$E21_BASE"
printf '\n-- Demonstration: E5-only committed input\n' >> fixtures/e5/api.sql
git add fixtures/e5/api.sql
git -c user.name='E21 demonstration' -c user.email=e21@example.invalid commit -m 'demo: E5-only committed input'
apxTest run --base "$E21_BASE" --explain
apxTest run --base "$E21_BASE" --out "$E21_SELECT_WORK/e5-selected"
apxTest verify --evidence "$E21_SELECT_WORK/e5-selected/evidence.json" --required e5
printf 'Selective demonstration outputs: %s\n' "$E21_SELECT_WORK"
