#!/usr/bin/env bash
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
source scripts/apex-lab-common.sh
if ! p info >/dev/null 2>&1; then podman machine start --update-connection=false "$APEX_PODMAN_CONNECTION"; fi
p start ${APEX_DB_CONTAINER}
ready=false
for ((attempt=0; attempt<180; attempt++)); do
  if p exec ${APEX_DB_CONTAINER} healthcheck.sh >/dev/null 2>&1; then ready=true; break; fi
  sleep 2
done
if [ "$ready" != true ]; then echo 'Database startup timed out.' >&2; exit 1; fi
p start ${APEX_ORDS_CONTAINER}
for ((attempt=0; attempt<90; attempt++)); do
  if curl -fsS http://127.0.0.1:${APEX_HTTP_PORT}/ords/ >/dev/null 2>&1; then
    echo "APEX available at http://127.0.0.1:${APEX_HTTP_PORT}/ords/"
    exit 0
  fi
  sleep 2
done
echo 'ORDS startup timed out; inspect podman logs apex-ords.' >&2
exit 1
