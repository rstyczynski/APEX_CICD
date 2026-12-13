#!/usr/bin/env bash
# Remove the resources belonging to one E.29 exercise.
set -u
set -o pipefail

if [[ $# != 1 ]]; then
  printf 'Usage: bash cleanup.sh EXERCISE_DIRECTORY\n' >&2
  exit 1
fi
if [[ -z ${E29_DB_CONNECT:-} || -z ${E29_ORDS_URL:-} ]]; then
  printf '%s\n' 'Set E29_DB_CONNECT and E29_ORDS_URL to the values used for this exercise.' >&2
  exit 1
fi

work=$(cd -- "$1" && pwd -P) || exit 1
progress=$(cd -- "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd -P) || exit 1
if [[ ${work##*/} != e29-lesson.?????? || $progress != "$work/progress" ]] ||
   [[ $(git -C "$progress" remote get-url origin) != https://github.com/rstyczynski/APEX_CICD.git ]]; then
  printf 'Refusing cleanup outside a generated E.29 exercise directory.\n' >&2
  exit 1
fi

private="$work/private"
marker="$private/E29_QUALIFIED.owned"
log="$private/cleanup.log"
if [[ -L $private || -L $marker || -L $log ]]; then
  printf 'Refusing cleanup through a symlink in the private cleanup paths.\n' >&2
  exit 1
fi

if [[ -f $marker ]]; then
  (
    umask 077
    if [[ -s $marker ]]; then
      python3 "$progress/sprint-work/E.29/training_target.py" remove "$work"
    elif [[ $E29_DB_CONNECT != //127.0.0.1:1521/FREEPDB1 ||
            $E29_ORDS_URL != http://127.0.0.1:8080/ords/ ]]; then
      printf 'This older exercise has no database binding. Select its original local Podman lab.\n' >&2
      exit 1
    else
      unset APEX_TRAINING_TARGET
      python3 "$progress/docs/training/scripts/cleanup_target.py" e29-migration
    fi
  ) > "$log" 2>&1 && grep -Ex 'TUTORIAL_TARGET_REMOVED (E29_QUALIFIED 829003|E29_RUN_8291[0-9]{2} 8291[0-9]{2})' "$log" || {
    printf 'Target cleanup did not complete. See %s\n' "$log" >&2
    exit 1
  }
  rm -f -- "$marker" || exit 1
else
  printf 'This exercise folder has no recorded training target.\n'
fi

if [[ -f $private/e29-mapping.properties ]]; then
  rm -f -- "$private/e29-mapping.properties" "$private/e29-app-url" || exit 1
fi

if [[ -d $private/sqlcl ]]; then
  rm -rf -- "$private/sqlcl" || exit 1
fi

printf 'Remove the entire exercise folder %s, including its checkouts and logs? [y/N] ' "$work"
read -r answer || exit 0
if [[ $answer == y ]]; then
  case "$(pwd -P)/" in
    "$work/"*)
      printf 'Leave the exercise folder before removing it.\n' >&2
      exit 1
      ;;
  esac
  rm -rf -- "$work"
fi
