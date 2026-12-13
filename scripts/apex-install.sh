#!/usr/bin/env bash
# Native platform installation selected by apex-lab.py; credentials are temporary.
set -Eeuo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
source scripts/apex-lab-common.sh
: "${APEX_CREDENTIALS_FILE:?The private credential adapter must supply its temporary file}"
: "${APEX_ARCHIVE:?A verified APEX archive is required}"
: "${APEX_INSTALL_LOG:?A disposable diagnostic path is required}"
stage=database-start
trap 'rc=$?; printf "NATIVE_STAGE_FAILED stage=%s exit=%s\n" "$stage" "$rc" >&2; exit "$rc"' ERR
printf 'NATIVE_STAGE=%s\n' "$stage"
bash scripts/apex-db-start.sh
stage=apex-extract
printf 'NATIVE_STAGE=%s\n' "$stage"
p cp "$APEX_ARCHIVE" "$APEX_DB_CONTAINER:/tmp/apex.zip"
p exec --user root "$APEX_DB_CONTAINER" bash -c 'cd /tmp && unzip -q apex.zip && chown -R oracle:oinstall /tmp/apex'
echo "Installing APEX $APEX_VERSION in $APEX_DB_CONTAINER (native apexins.sql)."
stage=apex-install
printf 'NATIVE_STAGE=%s\n' "$stage"
p exec -i --workdir /tmp/apex "$APEX_DB_CONTAINER" sqlplus -s / as sysdba < scripts/apex-db-install.sql > "$APEX_INSTALL_LOG" 2>&1
if grep -En '^ORA-[0-9]+:|^SP2-[0-9]+:' "$APEX_INSTALL_LOG"; then echo 'ERROR: native APEX installation failed.' >&2; exit 1; fi
stage=apex-configure
printf 'NATIVE_STAGE=%s\n' "$stage"
bash scripts/apex-configure.sh
stage=ords-install
printf 'NATIVE_STAGE=%s\n' "$stage"
bash scripts/apex-ords-install.sh
stage=service-start
printf 'NATIVE_STAGE=%s\n' "$stage"
bash scripts/apex-start.sh
stage=native-verify
printf 'NATIVE_STAGE=%s\n' "$stage"
bash scripts/apex-verify.sh
