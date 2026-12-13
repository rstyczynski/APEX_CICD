#!/usr/bin/env bash
# Foundation platform installer and pinned client setup.
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
root=$PWD
umask 077
fail() { printf '%s\n' "$*" >&2; exit 1; }
unset JAVA_TOOL_OPTIONS JDK_JAVA_OPTIONS _JAVA_OPTIONS
[[ $# -ge 1 ]] || fail 'Usage: setup-apex-lab.sh --install [stack options]|--check [stack options]|--tools'
if [[ ${APEX_TRAINING_TARGET+x} && $1 != --tools ]]; then
  [[ $1 == --check && $# == 1 ]] || fail 'Unset APEX_TRAINING_TARGET before installing a local Podman lab.'
  exec python3 docs/training/scripts/existing_target.py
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

case "$1" in
  --tools)
    [[ $# == 1 ]] || fail '--tools takes no stack options.'
    install_tools
    printf 'From this checkout, set E29_PREPARED_TOOLS to: %s\n' "$E29_PREPARED_TOOLS"
    ;;
  --install)
    shift
    # Deletion uses existing native cleanup and needs neither client downloads
    # nor Oracle/APEX installation. Let the Python parser validate all options.
    for option in "$@"; do
      case "$option" in
        --delete|--destroy) exec python3 scripts/apex-lab.py init --workspace "$@" ;;
      esac
    done
    install_tools
    exec python3 scripts/apex-lab.py init --workspace "$@"
    ;;
  --check)
    shift
    exec python3 scripts/apex-lab.py verify --workspace "$@"
    ;;
  --rebuild)
    fail 'The historical prepared-host --rebuild route is retired. It will not read or replace retained credentials. Inspect with apex-lab.py list, then inspect an existing selected stack through --install, or explicitly replace it with --install --replace.'
    ;;
  *) fail 'Usage: setup-apex-lab.sh --install [stack options]|--check [stack options]|--tools' ;;
esac
