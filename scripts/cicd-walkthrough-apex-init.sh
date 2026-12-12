#!/usr/bin/env bash
# Default initialization replaces every owned stack in the selected lab.
set -euo pipefail
cd "$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
exec python3 scripts/apex-lab.py init "$@"
