#!/usr/bin/env bash
# Invoke one visible SQLcl operation after checking exact release/build and project metadata.
set -euo pipefail
connection=$1
label=$2
mkdir -p "$GITHUB_WORKSPACE/result"
"$SQL_EXE" -version > "$GITHUB_WORKSPACE/result/tool.txt" 2>&1
grep -q '25.4.1.022.0618' "$GITHUB_WORKSPACE/result/tool.txt"
if [[ -f .dbtools/project.config.json ]]; then jq -e '.sqlcl.version == "25.4.1.0"' .dbtools/project.config.json; fi
input=$(mktemp "$RUNNER_TEMP/native-input.XXXXXX")
trap 'rm -f "$input"' EXIT
{
 printf '%s\n' 'whenever sqlerror exit failure rollback' 'whenever oserror exit failure rollback'
 if [[ "$connection" != - ]]; then printf 'connect -name %s\n' "$connection"; fi
 cat
 printf '\nexit\n'
} > "$input"
timeout 300 "$SQL_EXE" -home "$RUNNER_TEMP/private-sqlcl" -nohistory -noupdates -S -L /nolog < "$input" 2>&1 | tee "$GITHUB_WORKSPACE/result/$label.log"
if grep -En '^\s*(ORA-|PLS-|SP2-|ERROR|Error:)|SQLcl.*version.*mismatch' "$GITHUB_WORKSPACE/result/$label.log"; then return 1 2>/dev/null || false; fi
