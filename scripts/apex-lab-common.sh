# Sourced by the native Oracle/APEX installers. Defaults retain the original lab.
: "${APEX_PODMAN_CONNECTION:=apex-cicd}"
: "${APEX_DB_CONTAINER:=apex-db}"
: "${APEX_ORDS_CONTAINER:=apex-ords}"
: "${APEX_DATA_VOLUME:=apex-data}"
: "${APEX_CONFIG_VOLUME:=apex-ords-config}"
: "${APEX_IMAGES_VOLUME:=apex-images}"
: "${APEX_NETWORK:=apex-net}"
: "${APEX_DB_SECRET:=apex-db-password}"
: "${APEX_DB_PORT:=1521}"
: "${APEX_HTTP_PORT:=8080}"
: "${APEX_VERSION:=24.2}"
: "${APEX_DATABASE_VERSION:=23.26.3}"
APEX_LABEL_ARGS=()
if [[ -n ${APEX_LAB_ID:-} ]]; then
  APEX_LABEL_ARGS=(--label "io.apex-cicd.lab=$APEX_LAB_ID" --label "io.apex-cicd.stack=$APEX_STACK_ID")
fi
p() { podman --connection "$APEX_PODMAN_CONNECTION" "$@"; }
