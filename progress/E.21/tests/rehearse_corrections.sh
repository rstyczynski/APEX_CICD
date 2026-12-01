#!/usr/bin/env bash
set -euo pipefail
E21_PROGRESS_ROOT=$(git rev-parse --show-toplevel)
E21_CORRECTION_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e21-corrected-guide.XXXXXXXX")
git clone --quiet https://github.com/rstyczynski/APEX_CICD_E.21.git "$E21_CORRECTION_WORK/candidate"
cd "$E21_CORRECTION_WORK/candidate"
git checkout --detach e79a355e42352f3b9a98b3a161ba5ebd96b4388b
npm ci --ignore-scripts
export APXTEST_ROOT="$PWD"
export APXTEST_POLICY_COMMIT=e79a355e42352f3b9a98b3a161ba5ebd96b4388b
export APXTEST_CONNECT=127.0.0.1:1521/FREEPDB1
export APXTEST_ADMIN_COMMAND='["podman","--connection","apex-cicd","exec","-i","apex-db","sqlplus","-s","/ as sysdba"]'
node bin/apxTest.cjs run --all --out "$E21_CORRECTION_WORK/bulk"
node bin/apxTest.cjs verify --evidence "$E21_CORRECTION_WORK/bulk/evidence.json"
E21_COMMITTED_HEAD=$(git rev-parse HEAD)
for E21_FLAG in assume-unchanged skip-worktree; do
  git update-index "--$E21_FLAG" fixtures/e6/schema.sql
  printf '\n-- Hidden source edit for the correction demonstration\n' >> fixtures/e6/schema.sql
  test -z "$(git diff --name-only HEAD)"
  if node bin/apxTest.cjs run --all --out "$E21_CORRECTION_WORK/blocked-$E21_FLAG"; then
    printf 'Unexpected acceptance\n'
    false
  else
    printf 'Observed required hidden-input refusal: %s\n' "$E21_FLAG"
  fi
  test ! -d "$E21_CORRECTION_WORK/blocked-$E21_FLAG"
  test "$(git rev-parse HEAD)" = "$E21_COMMITTED_HEAD"
  git show HEAD:fixtures/e6/schema.sql > fixtures/e6/schema.sql
  git update-index "--no-$E21_FLAG" fixtures/e6/schema.sql
  node bin/apxTest.cjs verify --evidence "$E21_CORRECTION_WORK/bulk/evidence.json"
done
printf '\nUnrelated README-only demonstration\n' >> README.md
git add README.md
git -c user.name='E21 demonstration' -c user.email=e21@example.invalid commit -m 'docs: unrelated correction demonstration'
node bin/apxTest.cjs verify --evidence "$E21_CORRECTION_WORK/bulk/evidence.json"
E21_LINK_WORK="$E21_CORRECTION_WORK/linked-candidate"
git clone --quiet "$E21_CORRECTION_WORK/candidate" "$E21_LINK_WORK"
mkdir -p "$E21_LINK_WORK/docs"
mv "$E21_LINK_WORK/fixtures/e5" "$E21_LINK_WORK/docs/e5-linked"
ln -s ../docs/e5-linked "$E21_LINK_WORK/fixtures/e5"
git -C "$E21_LINK_WORK" add docs/e5-linked fixtures/e5
git -C "$E21_LINK_WORK" -c user.name='E21 demonstration' -c user.email=e21@example.invalid commit -m 'test: committed directory-link input'
if APXTEST_ROOT="$E21_LINK_WORK" node "$E21_CORRECTION_WORK/candidate/bin/apxTest.cjs" run --all --out "$E21_CORRECTION_WORK/blocked-directory-link"; then
  printf 'Unexpected acceptance of a committed directory link\n'
  false
else
  printf 'Observed required refusal of committed Git mode120000 at fixtures/e5\n'
fi
test ! -d "$E21_CORRECTION_WORK/blocked-directory-link"
if APXTEST_ROOT="$E21_LINK_WORK" node "$E21_CORRECTION_WORK/candidate/bin/apxTest.cjs" verify --evidence "$E21_CORRECTION_WORK/bulk/evidence.json"; then
  printf 'Unexpected reuse after the directory-link change\n'
  false
else
  printf 'Observed required evidence refusal for the linked candidate\n'
fi
printf 'Verified demonstration source/output: %s\n' "$E21_CORRECTION_WORK"
