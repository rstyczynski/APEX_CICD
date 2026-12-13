#!/usr/bin/env bash
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
source "${APEX_CREDENTIALS_FILE:-.local-apex/credentials.env}"
source scripts/apex-images.env
source scripts/apex-lab-common.sh
if p container exists ${APEX_DB_CONTAINER}; then
  echo "${APEX_DB_CONTAINER} already exists. Use podman start for a restart, or the documented full reset." >&2
  exit 1
fi
images_mount=${APEX_IMAGES_VOLUME}:/opt/apex-images:z
if [[ ${APEX_REUSE_SHARED_RESOURCES:-} == 1 ]]; then
  p network exists ${APEX_NETWORK}
  p volume exists ${APEX_IMAGES_VOLUME}
  images_mount=${APEX_IMAGES_VOLUME}:/opt/apex-images:ro
else
  if [[ ${APEX_REUSE_NETWORK:-} == 1 ]]; then
    : "${APEX_REUSE_NETWORK_ID:?A retained native network identity is required}"
    actual_network_id=$(p network inspect --format '{{.ID}}' "$APEX_NETWORK")
    [[ $actual_network_id == "$APEX_REUSE_NETWORK_ID" ]] || { echo 'Retained shared network identity changed.' >&2; exit 1; }
  else
    p network create "${APEX_LABEL_ARGS[@]}" ${APEX_NETWORK}
  fi
  p volume create "${APEX_LABEL_ARGS[@]}" ${APEX_IMAGES_VOLUME}
fi
p volume create "${APEX_LABEL_ARGS[@]}" ${APEX_DATA_VOLUME}
p volume create "${APEX_LABEL_ARGS[@]}" ${APEX_CONFIG_VOLUME}
printf '%s' "$ORACLE_PASSWORD" | p secret create "${APEX_LABEL_ARGS[@]}" ${APEX_DB_SECRET} -
p run -d "${APEX_LABEL_ARGS[@]}" --name ${APEX_DB_CONTAINER} --network ${APEX_NETWORK} \
  -p 127.0.0.1:${APEX_DB_PORT}:1521 \
  --secret ${APEX_DB_SECRET} \
  -e ORACLE_PASSWORD_FILE=/run/secrets/${APEX_DB_SECRET} \
  -v ${APEX_DATA_VOLUME}:/opt/oracle/oradata \
  -v "$images_mount" "$DB_IMAGE"
for ((attempt=0; attempt<180; attempt++)); do
  if p exec ${APEX_DB_CONTAINER} healthcheck.sh >/dev/null 2>&1; then
    echo 'Database ready.'
    exit 0
  fi
  sleep 5
done
p logs --tail 80 ${APEX_DB_CONTAINER}
echo 'Database was not ready within 15 minutes.' >&2
exit 1
