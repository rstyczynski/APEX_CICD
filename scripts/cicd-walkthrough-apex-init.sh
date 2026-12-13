#!/usr/bin/env bash
# Create a selected stack, report it if present, or explicitly replace it with --replace.
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
exec python3 scripts/apex-lab.py init "$@"
