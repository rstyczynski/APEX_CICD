#!/usr/bin/env bash
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
source "${APEX_CREDENTIALS_FILE:-.local-apex/credentials.env}"
source scripts/apex-lab-common.sh
# Pass the requested release to native SQL*Plus; never count a hard-coded schema.
p cp scripts/apex-db-verify.sql "$APEX_DB_CONTAINER:/tmp/apex-lab-verify.sql" >/dev/null
p exec -i "$APEX_DB_CONTAINER" sqlplus -s / as sysdba @/tmp/apex-lab-verify.sql "$APEX_VERSION"
# Password sent on stdin, never argv. Authentication traverses the published port.
{
  printf '%s\n' 'whenever oserror exit failure' 'whenever sqlerror exit failure' 'set echo off verify off heading off feedback off pages 0 define off'
  printf 'connect SYSTEM/"%s"@//host.containers.internal:%s/FREEPDB1\n' "$ORACLE_PASSWORD" "$APEX_DB_PORT"
  printf "select 'DATABASE_RELEASE=' || version_full from product_component_version where product like 'Oracle%%';\n"
  printf '%s\n' 'exit'
} | p exec -i "$APEX_DB_CONTAINER" sqlplus -s /nolog
umask 077
verify_dir=$(mktemp -d "${TMPDIR:-/tmp}/apex-verify.XXXXXX")
trap 'rm -r -- "$verify_dir"' EXIT
base="http://127.0.0.1:$APEX_HTTP_PORT"
curl -fsSL --max-time 30 --cookie-jar "$verify_dir/cookies" --cookie "$verify_dir/cookies" \
  "$base/ords/apex_admin" -o "$verify_dir/login.html"
grep -q 'Oracle APEX Administration Services' "$verify_dir/login.html"
curl -fsS --max-time 15 "$base/i/apex_version.txt" -o "$verify_dir/version.txt"
grep -Fq "$APEX_VERSION" "$verify_dir/version.txt"
echo "APEX_HTTP_READY $base/ords/apex_admin APEX=$APEX_VERSION"
