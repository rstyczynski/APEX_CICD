#!/usr/bin/env bash
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
source "${APEX_CREDENTIALS_FILE:-.local-apex/credentials.env}"
source scripts/apex-lab-common.sh
# Avoid SQL*Plus ACCEPT ... HIDE: it does not reliably read piped stdin.
# Generated passwords contain only letters, digits, underscore and # (no SQL quotes).
{
  printf '%s\n' 'whenever oserror exit failure rollback' 'whenever sqlerror exit failure rollback' \
    'set echo off verify off define off' 'alter session set container=FREEPDB1;'
  printf "begin apex_instance_admin.create_or_update_admin_user(p_username=>'ADMIN',p_email=>'admin@localhost',p_password=>'%s'); commit; end;\n/\n" "$APEX_ADMIN_PASSWORD"
  printf '@apex_rest_config_core.sql ./ %s %s\n' "$ORDS_PASSWORD" "${APEX_REST_PUBLIC_USER_PASSWORD:-$ORDS_PASSWORD}"
  printf '%s\n' \
    'alter user ANONYMOUS account unlock;' \
    'alter user APEX_PUBLIC_USER account unlock;' 'exit'
} | p exec -i --workdir /tmp/apex ${APEX_DB_CONTAINER} sqlplus -s / as sysdba
