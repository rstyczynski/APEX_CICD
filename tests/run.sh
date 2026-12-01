#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."
suite=''
list_only=0
manifest=tests/manifests/component_delivery.manifest
while (($#)); do
  case "$1" in
    --smoke|--unit|--integration) suite=${1#--}; shift ;;
    --list) list_only=1; shift ;;
    --new-only) manifest=$2; shift 2 ;;
    --component) manifest="tests/manifests/component_$2.manifest"; shift 2 ;;
    *) echo "Unknown test option: $1" >&2; exit 2 ;;
  esac
done
[[ -n "$suite" && -f "$manifest" ]] || { echo 'Specify a suite and an existing manifest.' >&2; exit 2; }
# Validate all records before sourcing tests or starting an external fixture.
# The validated selection is ephemeral, never a cached test result.
validation_reader="$(dirname "${BASH_SOURCE[0]}")/validation_manifest.py"
if [[ -f "$validation_reader" ]]; then
  selected=$(python3 "$validation_reader" "$suite" "$manifest") || exit $?
else
  echo 'Missing manifest preflight reader' >&2; exit 2
fi
if ((list_only)); then printf '%s\n' "$selected"; exit 0; fi
if [[ "$suite" == integration && "${APEX_CICD_ISOLATED_E1:-}" != 1 ]] && rg -q '^integration:test_(development|release|controls)\.sh:' "$manifest"; then
  exec python3 tests/legacy_regression.py --integration --new-only "$manifest"
fi
count=0
failed=0
while IFS=: read -r level script function || [[ -n "$level$script$function" ]]; do
  [[ "$level" == "$suite" ]] || continue
  [[ "$script" =~ ^test_[a-z_]+\.sh$ && "$function" =~ ^test_[A-Za-z0-9_]+$ ]] || { echo 'Invalid manifest entry' >&2; exit 2; }
  count=$((count+1))
  echo "RUN $level:$script:$function"
  ( set -e; source "tests/$level/$script"; "$function" ) </dev/null
  result=$?
  if ((result==0)); then
    echo "PASS $function"
  else
    echo "FAIL $function"
    failed=$((failed+1))
  fi
done <<< "$selected"
echo "Tests: $count; failed: $failed"
((count>0 && failed==0))
