#!/bin/bash
# Native macOS entry point. Read-only commands never bootstrap tools.
set -euo pipefail
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)
if [[ $(uname -s) != Darwin ]]; then
  printf '%s\n' 'Foundation setup/readiness currently supports macOS only. Windows: PBI-140; Linux: PBI-141. No installation attempted.' >&2
  exit 2
fi
# Discover native Homebrew without relying on a login shell or inherited PATH.
foundation_brew=$(command -v brew || true)
for candidate in /opt/homebrew/bin/brew /usr/local/bin/brew; do
  if [[ -z $foundation_brew && -x $candidate ]]; then foundation_brew=$candidate; fi
done
if [[ -n $foundation_brew ]]; then
  export PATH="$(dirname "$foundation_brew"):/usr/bin:/bin:/usr/sbin:/sbin:${PATH:-}"
fi
foundation_python=$(command -v python3 || true)
if [[ -z $foundation_python ]] || ! "$foundation_python" -c 'import sys; sys.exit(sys.version_info < (3,10))' 2>/dev/null; then
  if [[ ${1:-} == setup && -n $foundation_brew ]]; then
    "$foundation_brew" install python
    foundation_python="$($foundation_brew --prefix python)/bin/python3"
  else
    printf '%s\n' 'Python 3.10+ is required. Install Homebrew from https://brew.sh/ then run brew install python. Readiness installed nothing.' >&2
    exit 2
  fi
fi
exec "$foundation_python" "$root/scripts/foundation.py" "$@"
