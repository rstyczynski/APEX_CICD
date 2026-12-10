#!/usr/bin/env bash
# docs/deploy.md sections 4–9: database/APEX/ORDS only; no project/user-area provisioning.
set -Eeuo pipefail
ROOT="$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
cd "$ROOT"
[ "$#" -eq 0 ] || { echo 'Usage: bash scripts/cicd-walkthrough-apex-init.sh' >&2; exit 2; }
p() { printf 'OPERATION: podman --connection apex-cicd'; printf ' %q' "$@"; printf '\n'; podman --connection apex-cicd "$@"; }
podman --connection apex-cicd info >/dev/null
volumes=(apex-data apex-ords-config)
if [[ ${APEX_REUSE_SHARED_RESOURCES:-} != 1 ]]; then
 volumes+=(apex-images)
fi
for resource in "${volumes[@]}"; do
 if podman --connection apex-cicd volume exists "$resource"; then echo "ERROR: $resource exists; complete explicit cleanup first." >&2; exit 1; fi
done
for container in apex-db apex-ords; do
 if podman --connection apex-cicd container exists "$container"; then echo "ERROR: $container exists; complete explicit cleanup first." >&2; exit 1; fi
done
umask 077
credentials_file="${APEX_CREDENTIALS_FILE:-.local-apex/credentials.env}"
if [[ -n ${APEX_CREDENTIALS_FILE:-} && ! -f $credentials_file ]]; then
 echo 'The explicitly selected platform credential file does not exist.' >&2
 exit 1
fi
if [ ! -f "$credentials_file" ]; then
 printf 'ORACLE_PASSWORD=Aa1_%s\nAPEX_ADMIN_PASSWORD=Aa1#%s\nORDS_PASSWORD=Aa1_%s\n' "$(openssl rand -hex 16)" "$(openssl rand -hex 16)" "$(openssl rand -hex 16)" > "$credentials_file"
fi
chmod 600 "$credentials_file"
printf '%s  %s\n' a7ad0ba94f70b2d581f7dde97fe27cd07afc98c32ecc146d89fd70cce9b76456 .local-apex/apex_24.2.zip | shasum -a 256 -c -
bash scripts/apex-db-start.sh
p cp .local-apex/apex_24.2.zip apex-db:/tmp/apex_24.2.zip
p exec --user root apex-db bash -c 'cd /tmp && unzip -q apex_24.2.zip && chown -R oracle:oinstall /tmp/apex'
echo 'OPERATION: install APEX using scripts/apex-db-install.sql; full output in .local-apex/apex-install.log'
podman --connection apex-cicd exec -i --workdir /tmp/apex apex-db sqlplus -s / as sysdba < scripts/apex-db-install.sql > .local-apex/apex-install.log 2>&1
if grep -En '^ORA-[0-9]+:|^SP2-[0-9]+:' .local-apex/apex-install.log; then echo 'ERROR: inspect APEX installation log.' >&2; exit 1; fi
bash scripts/apex-configure.sh
if [[ -n ${APEX_CREDENTIALS_FILE:-} ]]; then
 bash scripts/apex-ords-install.sh
else
 bash scripts/apex-ords-install.sh > .local-apex/ords-install.log 2>&1
fi
bash scripts/apex-start.sh
bash scripts/apex-verify.sh
echo 'PASS APEX init: database/APEX/ORDS only. No project schemas, workspaces, developer accounts or application areas created.'
if [[ -z ${APEX_CREDENTIALS_FILE:-} ]]; then
 echo 'NEXT: initialize project control, provision named areas and configure each developer separately; see the walkthrough.'
fi
