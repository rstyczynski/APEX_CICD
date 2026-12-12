#!/usr/bin/env bash
# Standalone selected/all-stack cleanup; never moves host evidence or credentials.
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
if [[ ${1:-} == --preflight ]]; then
  shift
  exec python3 scripts/apex-lab.py cleanup --all --dry-run "$@"
fi
if [[ ${1:-} == --run ]]; then shift; fi
if [[ $# == 0 ]]; then set -- --all; fi
exec python3 scripts/apex-lab.py cleanup "$@"
