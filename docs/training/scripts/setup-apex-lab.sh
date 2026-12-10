#!/usr/bin/env bash
# Provision or check the Foundation tutorial lab using the native project installers.
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
root=$PWD
umask 077
p() { podman --connection apex-cicd "$@"; }
fail() { printf '%s\n' "$*" >&2; exit 1; }

if [[ $# -ne 1 || ( $1 != --install && $1 != --rebuild && $1 != --check && $1 != --tools ) ]]; then
  fail 'Usage: bash docs/training/scripts/setup-apex-lab.sh --install|--rebuild|--check|--tools'
fi
unset JAVA_TOOL_OPTIONS JDK_JAVA_OPTIONS _JAVA_OPTIONS
unset APEX_REUSE_SHARED_RESOURCES
workspace_secrets=${APEX_LAB_SECRETS_FILE:-}
if [[ $1 == --rebuild ]]; then
  export APEX_REUSE_SHARED_RESOURCES=1
  workspace_secrets=${workspace_secrets:-$HOME/projects/APEX_CICD/.local-apex/e1-secrets.json}
fi

fetch_checked() {
  local file=$1 url=$2 hash=$3
  if [[ ! -f $file ]]; then
    curl -fL --retry 3 -o "$file.download" "$url"
    printf '%s  %s\n' "$hash" "$file.download" | shasum -a 256 -c -
    mv "$file.download" "$file"
  fi
  printf '%s  %s\n' "$hash" "$file" | shasum -a 256 -c -
}

install_tools() {
  [[ $(uname -s) == Darwin && $(uname -m) == arm64 ]] || fail 'The pinned download route targets Apple Silicon macOS.'
  mkdir -p .local-apex/tools
  fetch_checked .local-apex/tools/java21.tar.gz \
    'https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.12.1%2B1/OpenJDK21U-jdk_aarch64_mac_hotspot_21.0.12.1_1.tar.gz' \
    3623232f33a9c3baadf304480b2535f9a3cba8a58d42ecbb438ba267315d9998
  fetch_checked .local-apex/tools/sqlcl-25.4.1.022.0618.zip \
    https://download.oracle.com/otn_software/java/sqldeveloper/sqlcl-25.4.1.022.0618.zip \
    b717d83aa1a7ada2ca38e7c8be5b369ea6a2f9f50c5fdb55e18d263b471ecab9
  if [[ ! -x .local-apex/tools/jdk-21.0.12.1+1/Contents/Home/bin/java ]]; then
    tar -xzf .local-apex/tools/java21.tar.gz -C .local-apex/tools
  fi
  if [[ ! -x .local-apex/tools/sqlcl-25.4.1.022.0618/sqlcl/bin/sql ]]; then
    unzip -qo .local-apex/tools/sqlcl-25.4.1.022.0618.zip -d .local-apex/tools/sqlcl-25.4.1.022.0618
    chmod u+x .local-apex/tools/sqlcl-25.4.1.022.0618/sqlcl/bin/sql
  fi
  export E29_PREPARED_TOOLS="$root/.local-apex/tools"
  export JAVA_HOME="$E29_PREPARED_TOOLS/jdk-21.0.12.1+1/Contents/Home"
  export PATH="$JAVA_HOME/bin:$E29_PREPARED_TOOLS/sqlcl-25.4.1.022.0618/sqlcl/bin:$PATH"
}

if [[ $1 == --tools ]]; then
  install_tools
  printf 'From this checkout, set E29_PREPARED_TOOLS to: %s\n' "$E29_PREPARED_TOOLS"
  exit
fi
if [[ ${APEX_TRAINING_TARGET+x} ]]; then
  [[ $1 == --check ]] || fail 'Unset APEX_TRAINING_TARGET to install the local Podman lab.'
  exec python3 docs/training/scripts/existing_target.py
fi
command -v podman >/dev/null || fail 'Install Podman first using Foundation prerequisites.'

check_lab() {
  local java_version sql_version missing=0
  if command -v java >/dev/null; then
    if java_version=$(java -version 2>&1) && [[ $java_version == *'21.0.12.1+1'* ]]; then
      printf '%s\n' '1. Java — OK'
    else
      printf '%s\n' '1. Java — expected 21.0.12.1+1' >&2
      missing=1
    fi
  else
    printf '%s\n' '1. Java — MISSING FROM PATH' >&2
    missing=1
  fi
  if command -v sql >/dev/null; then
    if sql_version=$(sql -noupdates -version) &&
      [[ $sql_version == *'Release 25.4.1.0 '* && $sql_version == *'Build: 25.4.1.022.0618' ]]; then
      printf '%s\n' '2. SQLcl — OK'
    else
      printf '%s\n' '2. SQLcl — expected 25.4.1.0 build 25.4.1.022.0618' >&2
      missing=1
    fi
  else
    printf '%s\n' '2. SQLcl (sql) — MISSING FROM PATH' >&2
    missing=1
  fi
  if [[ -n ${JAVA_HOME:-} && ! "$JAVA_HOME/bin/java" -ef "$(command -v java)" ]]; then
    printf '%s\n' '3. JAVA_HOME — points to a different Java' >&2
    missing=1
  fi
  [[ $missing == 0 ]] || fail 'Use Foundation prerequisites to put the pinned Java and SQLcl on PATH, then rerun the lab check.'
  p exec apex-db healthcheck.sh >/dev/null || fail 'Oracle is unavailable on the apex-cicd connection.'
  curl -fsS --max-time 10 -o /dev/null http://127.0.0.1:8080/ords/ || fail 'ORDS is unavailable on localhost:8080.'
  local apex_version
  apex_version=$(curl -fsS --max-time 10 http://127.0.0.1:8080/i/apex_version.txt)
  [[ $apex_version == *24.2* ]] || fail 'Expected APEX 24.2 static files on localhost:8080.'
  python3 docs/training/scripts/provision-apex-workspace.py --check
  printf '%s\n' "$sql_version" 'APEX_TRAINING_LAB_READY'
}

if [[ $1 == --check ]]; then
  check_lab
  exit
fi

[[ $(uname -s) == Darwin && $(uname -m) == arm64 ]] || fail 'The pinned native lab installer currently targets Apple Silicon macOS. See Foundation prerequisites.'
: "${APEX_TRAINING_STATE_DIR:?Select a private lab state directory outside every checkout}"
export APEX_CREDENTIALS_FILE
APEX_CREDENTIALS_FILE=$(python3 - "$root" "$APEX_TRAINING_STATE_DIR" <<'PY'
import sys
from pathlib import Path
root, target = map(lambda value: Path(value).expanduser().resolve(), sys.argv[1:])
if target.is_relative_to(root) or any((parent / '.git').exists() for parent in (target, *target.parents)):
    raise SystemExit('Choose a lab state directory outside all Git checkouts.')
if target.exists():
    raise SystemExit('Choose a new private lab state directory. Use --check for an installed lab.')
print(target / 'platform.env')
PY
)
if ! p info >/dev/null 2>&1; then
  machines=$(podman machine list --format '{{.Name}}')
  if grep -Fxq apex-cicd <<<"$machines"; then
    podman machine start --update-connection=false apex-cicd
  else
    podman machine init --cpus 4 --memory 6144 --disk-size 30 --now --update-connection=false apex-cicd
  fi
fi
p info >/dev/null
for container in apex-db apex-ords; do
  if p container exists "$container"; then fail "Existing $container. This installer only creates an empty owned lab."; fi
done
for volume in apex-data apex-ords-config; do
  if p volume exists "$volume"; then fail "Existing $volume. Inspect the partial lab before retrying."; fi
done
if p secret inspect apex-db-password >/dev/null 2>&1; then
  fail 'Existing database secret. Inspect the partial lab before retrying.'
fi
if [[ $1 == --install ]] && { p network exists apex-net || p volume exists apex-images; }; then
  fail 'Existing lab network or APEX static files. Use --rebuild after the database and ORDS resources have been removed.'
fi
if [[ $1 == --rebuild ]]; then
  p network exists apex-net && p volume exists apex-images ||
    fail 'Rebuild requires the retained apex-net network and apex-images volume. For a fresh lab use --install.'
fi

if [[ -z $workspace_secrets && ! -t 0 ]]; then
  fail 'Run setup from a private interactive terminal for the LAB_USER password prompts.'
fi
for port in 1521 8080; do
  if nc -z 127.0.0.1 "$port"; then fail "Local port $port is already in use."; fi
done

install_tools
fetch_checked .local-apex/apex_24.2.zip \
  https://download.oracle.com/otn_software/apex/apex_24.2.zip \
  a7ad0ba94f70b2d581f7dde97fe27cd07afc98c32ecc146d89fd70cce9b76456

source scripts/apex-images.env
p pull "$DB_IMAGE"
p pull "$ORDS_IMAGE"
if [[ $1 == --rebuild ]]; then
  p run --rm --pull=never --network none --entrypoint /bin/sh \
    -v apex-images:/opt/oracle/apex/images:ro "$ORDS_IMAGE" \
    -c 'grep -Fq 24.2 /opt/oracle/apex/images/apex_version.txt' ||
    fail 'The retained apex-images volume must contain APEX 24.2 static files.'
fi
state_dir=$(dirname "$APEX_CREDENTIALS_FILE")
mkdir -p "$(dirname "$state_dir")"
mkdir -m 700 "$state_dir"
(set -o noclobber; printf 'ORACLE_PASSWORD=Aa1_%s\nAPEX_ADMIN_PASSWORD=Aa1#%s\nORDS_PASSWORD=Aa1_%s\n' \
  "$(openssl rand -hex 16)" "$(openssl rand -hex 16)" "$(openssl rand -hex 16)" > "$APEX_CREDENTIALS_FILE")

# Filter installer diagnostics before they reach the learner's terminal.
python3 - "$APEX_CREDENTIALS_FILE" <<'PY'
import subprocess
import sys
from pathlib import Path
secrets = [line.split('=', 1)[1] for line in Path(sys.argv[1]).read_text().splitlines()]
with subprocess.Popen(['bash', 'scripts/cicd-walkthrough-apex-init.sh'], stdout=subprocess.PIPE,
                      stderr=subprocess.STDOUT, text=True) as installer:
    for line in installer.stdout:
        for value in secrets:
            line = line.replace(value, '[REDACTED]')
        print(line, end='', flush=True)
    raise SystemExit(installer.wait())
PY
if [[ -n $workspace_secrets ]]; then
  python3 docs/training/scripts/provision-apex-workspace.py --secrets-file "$workspace_secrets"
else
  python3 docs/training/scripts/provision-apex-workspace.py
fi
check_lab
printf 'From this checkout, set E29_PREPARED_TOOLS to: %s\n' "$E29_PREPARED_TOOLS"
