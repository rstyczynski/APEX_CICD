#!/usr/bin/env bash
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
source "${APEX_CREDENTIALS_FILE:-.local-apex/credentials.env}"
source scripts/apex-images.env
source scripts/apex-lab-common.sh
# Recheck immediately before the Java installer: workloads may grow after admission.
available_kib=$(podman machine ssh "$APEX_PODMAN_CONNECTION" cat /proc/meminfo | awk '/^MemAvailable:/ {print $2}')
if [[ ! $available_kib =~ ^[0-9]+$ ]]; then
  echo 'ERROR: Cannot read VM available memory before ORDS installation.' >&2
  exit 1
fi
if (( available_kib < 2097152 )); then
  printf 'ERROR: Insufficient VM memory before ORDS installation: %s KiB available; need 2097152 KiB. Inspect VM workloads before retrying.\n' "$available_kib" >&2
  exit 1
fi
# Keep matching static files in a named volume in the same VM.
if [[ ${APEX_REUSE_SHARED_RESOURCES:-} != 1 ]]; then
  p exec --user root ${APEX_DB_CONTAINER} bash -c 'cp -r /tmp/apex/images/. /opt/apex-images/ && chmod -R a+rX /opt/apex-images'
fi
# Install as the normal image user, so wallet/config permissions match serving.
# Podman populates this new volume with the image directory's oracle ownership.
printf '%s\n%s\n' "${SYS_PASSWORD:-$ORACLE_PASSWORD}" "${ORDS_PUBLIC_USER_PASSWORD:-$ORDS_PASSWORD}" |
  p run --rm -i "${APEX_LABEL_ARGS[@]}" --name ${APEX_ORDS_CONTAINER}-install --network ${APEX_NETWORK} \
    -v ${APEX_CONFIG_VOLUME}:/etc/ords/config:z \
    -v ${APEX_IMAGES_VOLUME}:/opt/oracle/apex/images:ro,z \
    "$ORDS_IMAGE" install --admin-user SYS --proxy-user \
    --db-hostname ${APEX_DB_CONTAINER} --db-port 1521 --db-servicename FREEPDB1 \
    --gateway-mode proxied --gateway-user APEX_PUBLIC_USER \
    --feature-sdw true --feature-rest-enabled-sql true --feature-db-api true \
    --password-stdin
for setting in 'standalone.static.path /opt/oracle/apex/images' \
               'plsql.gateway.mode proxied'; do
  # Intentional split: the two tokens are the property name and its value.
  p run --rm "${APEX_LABEL_ARGS[@]}" --name ${APEX_ORDS_CONTAINER}-config -v ${APEX_CONFIG_VOLUME}:/etc/ords/config:z "$ORDS_IMAGE" config set $setting
done
p run -d "${APEX_LABEL_ARGS[@]}" --name ${APEX_ORDS_CONTAINER} --network ${APEX_NETWORK} \
  -p 127.0.0.1:${APEX_HTTP_PORT}:8080 \
  -v ${APEX_CONFIG_VOLUME}:/etc/ords/config:z \
  -v ${APEX_IMAGES_VOLUME}:/opt/oracle/apex/images:ro,z \
  --entrypoint /bin/bash "$ORDS_IMAGE" \
  -c 'exec ords --config /etc/ords/config serve'
