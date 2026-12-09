# Source this file in the E.29 Bash session to prepare the migration target.
# Keep the saved SQLcl connection and read-only checks available for deployment.

source "$E29_PROGRESS/sprint-work/E.29/checks.sh" &&
E29_SQL_HOME="$E29_WORK/private/sqlcl" && (
  E29_SCHEMA='E29_QUALIFIED'
  if test -e "$E29_WORK/private/$E29_SCHEMA.owned"; then
    printf '%s\n' 'The training schema was already created for this exercise.' \
      'If SQLcl saved e29_target, continue to Deploy the baseline.' \
      'If saving e29_target failed, inspect the previous setup output before retrying.'
    exit 1
  fi
  set -o pipefail
  set +x
  umask 077
  mkdir -p "$E29_SQL_HOME" || exit 1
  E29_APP='829003'
  nonce=$(openssl rand -hex 18) || exit 1
  E29_PASSWORD="Aa1_$nonce"
  {
    printf 'set echo off verify off define on\n'
    printf 'define e29_schema = %s\n' "$E29_SCHEMA"
    printf 'define e29_app = %s\n' "$E29_APP"
    printf 'define e29_password = %s\n' "$E29_PASSWORD"
    cat "$E29_PROGRESS/progress/E.29/tests/create-training-target.sql"
  } | podman --connection apex-cicd exec -i --user oracle apex-db sqlplus -s / as sysdba \
      > "$E29_WORK/private/$E29_SCHEMA-setup.log" 2>&1 || {
    printf 'Oracle could not create the training schema. Inspect %s in your private directory.\n' "$E29_WORK/private/$E29_SCHEMA-setup.log" >&2
    exit 1
  }
  grep -Fx FRESH_TRAINING_TARGET_PREPARED "$E29_WORK/private/$E29_SCHEMA-setup.log" || exit 1
  touch "$E29_WORK/private/$E29_SCHEMA.owned" || exit 1
  sql -nohistory -home "$E29_SQL_HOME" -S -L /nolog <<SQL || exit 1
set echo off verify off define off
whenever sqlerror exit failure rollback
connect -save e29_target -savepwd $E29_SCHEMA/"$E29_PASSWORD"@//127.0.0.1:1521/FREEPDB1
exit success
SQL
  printf '%s\n' 'Saved SQLcl connection e29_target for E29_QUALIFIED.'
)
