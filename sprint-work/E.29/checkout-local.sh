# Source this helper from Bash to try the local E.29 walkthrough before publication.
e29_checkout_local() {
  local source_root relative_path
  unset E29_PROGRESS
  source_root=$(cd -- "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd -P) || return
  E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-lesson.XXXXXX") || return
  git clone --depth 1 --filter=blob:none --sparse \
    --branch training/e29/walkthrough-v3.3.0 \
    https://github.com/rstyczynski/APEX_CICD.git "$E29_WORK/progress" || return
  git -C "$E29_WORK/progress" sparse-checkout set --no-cone \
    '/sprint-work/E.29/' '/progress/E.29/tests/' '/docs/training/scripts/' || return

  for relative_path in \
    sprint-work/E.29/training_target.py sprint-work/E.29/cleanup.sh \
    progress/E.29/tests/create-training-target.sh progress/E.29/tests/create-training-target.sql \
    docs/training/scripts/cleanup_target.sql
  do
    cp "$source_root/$relative_path" "$E29_WORK/progress/$relative_path" || return
  done

  cd -- "$E29_WORK/progress" || return
  E29_PROGRESS=$(pwd -P) || return
  export E29_LOCAL_PREVIEW_ROOT="$source_root"
  if [[ -d "$source_root/.local-apex/tools/jdk-21.0.12.1+1/Contents/Home" &&
        -x "$source_root/.local-apex/tools/sqlcl-25.4.1.022.0618/sqlcl/bin/sql" ]]; then
    export E29_PREPARED_TOOLS="$source_root/.local-apex/tools"
  fi
  printf 'Exercise folder: %s\n' "$E29_WORK"
}

e29_checkout_local
