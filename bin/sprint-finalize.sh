#!/usr/bin/env bash
# Run explicitly from this checkout, even when invoked from another directory.

sprint=""
extra_prompt=""
continue_dir=""
continue_run=false
interrupt_pending=false

usage() {
    cat <<'USAGE'
Usage: sprint-finalize.sh --sprint ID [--continue [RUN_DIR]] [--interrupt-pending] [--extra-prompt TEXT]

  --sprint ID          Sprint to complete (required).
  --continue          Resume this sprint's last saved chat in this checkout.
                      An optional RUN_DIR selects a specific previous run.
                      An active-turn error triggers one automatic recovery
                      with --interrupt-pending in the same saved chat.
  --interrupt-pending With --continue, interrupt the saved chat's active turn
                      before the first attempt (explicit recovery after Ctrl-C).
  --extra-prompt TEXT  Additional instructions for this sprint; may be repeated.
  -h, --help          Show this help.
USAGE
}

while [ "$#" -gt 0 ]; do
    case "$1" in
        --interrupt-pending)
            interrupt_pending=true
            shift
            ;;
        --continue)
            continue_run=true
            shift
            if [ "$#" -gt 0 ] && [[ "$1" != -* ]]; then
                continue_dir="$1"
                shift
            fi
            ;;
        --sprint|--extra-prompt)
            if [ "$#" -lt 2 ] || [ -z "$2" ]; then
                printf 'Option %s requires a nonempty value.\n' "$1" >&2
                exit 2
            fi
            case "$1" in
                --sprint) sprint="$2" ;;
                --extra-prompt)
                    if [ -n "$extra_prompt" ]; then
                        extra_prompt+=$'\n\n'
                    fi
                    extra_prompt+="$2"
                    ;;
            esac
            shift 2
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            printf 'Unknown option: %s\n' "$1" >&2
            usage >&2
            exit 2
            ;;
    esac
done

if [ "$interrupt_pending" = true ] && [ "$continue_run" != true ]; then
    printf 'Option --interrupt-pending requires --continue.\n' >&2
    exit 2
fi

if [ -z "$sprint" ]; then
    printf 'Option --sprint is required.\n' >&2
    usage >&2
    exit 2
fi

case "$sprint" in
    *[!a-zA-Z0-9._-]*|.*|-*)
        printf 'Invalid sprint ID: %s\n' "$sprint" >&2
        exit 2
        ;;
esac

# Resolve a supplied relative run directory before switching to the checkout.
if [ -n "$continue_dir" ]; then
    continue_dir=$(cd "$continue_dir" && pwd) || exit 2
fi
project_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd) || exit 1
cd "$project_root" || exit 1

# Only a run-directory pointer is stored here; chat state stays with its logs.
resume_dir="$project_root/.codex-cli/sprint-finalize"
resume_file="$resume_dir/$sprint.last-run"
if [ "$continue_run" = true ] && [ -z "$continue_dir" ]; then
    if [ ! -r "$resume_file" ] || [ ! -s "$resume_file" ]; then
        printf 'No saved run for Sprint %s in this checkout.\n' "$sprint" >&2
        exit 2
    fi
    continue_dir=$(cat "$resume_file") || exit 1
    if [ -z "$continue_dir" ] || [ ! -d "$continue_dir" ]; then
        printf 'Saved run directory for Sprint %s is unavailable: %s\n' \
            "$sprint" "$continue_dir" >&2
        exit 2
    fi
fi

# Templates are plain text. Replace only the supported placeholders; never eval.
master_file="$project_root/etc/sprint-finalize-master.prompt"
retry_file="$project_root/etc/sprint-finalize-retry.prompt"
for template_file in "$master_file" "$retry_file"; do
    if [ ! -r "$template_file" ] || [ ! -s "$template_file" ]; then
        printf 'Prompt template is unreadable or empty: %s\n' "$template_file" >&2
        exit 1
    fi
done
master_template=$(cat "$master_file") || exit 1
retry_template=$(cat "$retry_file") || exit 1
prompt=${master_template//'${sprint}'/"$sprint"}

if [ -n "$continue_dir" ]; then
    for saved_file in thread.json sprint.txt prompt.txt; do
        if [ ! -r "$continue_dir/$saved_file" ] || [ ! -s "$continue_dir/$saved_file" ]; then
            printf 'Cannot continue: missing or empty %s/%s\n' "$continue_dir" "$saved_file" >&2
            exit 2
        fi
    done
    saved_sprint=$(cat "$continue_dir/sprint.txt") || exit 1
    if [ "$saved_sprint" != "$sprint" ]; then
        printf 'Cannot continue Sprint %s from Sprint %s state.\n' "$sprint" "$saved_sprint" >&2
        exit 2
    fi
    prompt=$(cat "$continue_dir/prompt.txt") || exit 1
fi

if [ -n "$extra_prompt" ]; then
    prompt+="

Additional instructions for Sprint ${sprint}:
${extra_prompt}"
fi

for command_name in codex-cli tee awk mkfifo; do
    if ! command -v "$command_name" >/dev/null 2>&1; then
        printf 'Required command not found: %s\n' "$command_name" >&2
        exit 1
    fi
done

if [ -n "$continue_dir" ]; then
    run_dir="$continue_dir"
    log_dir=$(mktemp -d "$run_dir/continue.XXXXXX") || exit 1
else
    run_dir=$(mktemp -d "${TMPDIR:-/tmp}/sprint-finalize.XXXXXX") || exit 1
    log_dir="$run_dir"
fi
state_file="$run_dir/thread.json"
printf '%s\n' "$sprint" > "$run_dir/sprint.txt" || exit 1
printf '%s\n' "$prompt" > "$run_dir/prompt.txt" || exit 1
mkdir -p "$resume_dir" || exit 1
resume_tmp=$(mktemp "$resume_file.XXXXXX") || exit 1
printf '%s\n' "$run_dir" > "$resume_tmp" || exit 1
mv -f "$resume_tmp" "$resume_file" || exit 1
max_attempts=10

next_prompt="$prompt"
new_chat=(--new)
interrupt_args=()
active_recovery_attempted=$interrupt_pending
if [ "$interrupt_pending" = true ]; then
    interrupt_args=(--interrupt-pending)
fi
if [ -n "$continue_dir" ]; then
    new_chat=()
    next_prompt=${retry_template//'${sprint}'/"$sprint"}
    next_prompt=${next_prompt//'${rc}'/'interrupted run'}
    next_prompt=${next_prompt//'${prompt}'/"$prompt"}
fi

print_resume() {
    printf '\nResume with: bash %q --sprint %q --continue\n' \
        "$project_root/bin/sprint-finalize.sh" "$sprint" >&2
}
trap 'print_resume; exit 130' INT
trap 'print_resume; exit 143' TERM

printf 'Logs: %s\n' "$log_dir" >&2
print_resume

# Release the broker session only for a new chat; continuation uses saved state.
if [ -z "$continue_dir" ]; then
    codex-cli --broker stop
fi

for ((attempt = 1; attempt <= max_attempts; attempt++)); do
    output_file="$log_dir/attempt-$attempt.txt"
    diagnostic_file="$log_dir/attempt-$attempt-stderr.txt"
    diagnostic_pipe="$log_dir/attempt-$attempt-stderr.pipe"
    answer_file="$log_dir/attempt-$attempt-last-answer.txt"

    printf '\nAttempt %s/%s\n\n' "$attempt" "$max_attempts" >&2

    # Use codex-cli directly: hiai forces agentic output mode.
    # stdin remains attached to the terminal.
    # Keep CLI diagnostics separate from assistant output, but retain both live.
    # Wait for the stderr logger before inspecting its file or starting a retry.
    # A background FIFO reader is waitable even with macOS Bash 3.2.
    if ! mkfifo "$diagnostic_pipe"; then
        printf '\nCould not capture CLI diagnostics. Logs: %s\n' "$run_dir" >&2
        exit 1
    fi
    tee "$diagnostic_file" < "$diagnostic_pipe" >&2 &
    diagnostic_pid=$!
    if codex-cli --broker \
        "${new_chat[@]}" \
        "${interrupt_args[@]}" \
        --state "$state_file" \
        --interactive false \
        --approval accept \
        --approval-command accept \
        --approval-file accept \
        --approval-permissions accept \
        --json false \
        --agentic-error-code false \
        --debug false \
        --interim true \
        --progress true \
        --timeout 86400 \
        --prompt "$next_prompt" 2> "$diagnostic_pipe" |
        tee "$output_file"
    then
        statuses=("${PIPESTATUS[@]}")
    else
        statuses=("${PIPESTATUS[@]}")
    fi

    rc=${statuses[0]}
    log_rc=${statuses[1]}
    diagnostic_rc=0
    wait "$diagnostic_pid" || diagnostic_rc=$?
    rm -f "$diagnostic_pipe"
    # Apply interruption only to the next call, never to ordinary retries.
    interrupt_args=()

    if [ "$log_rc" -ne 0 ] || [ "$diagnostic_rc" -ne 0 ]; then
        printf '\nCould not save output. Logs: %s\n' "$run_dir" >&2
        if [ "$log_rc" -ne 0 ]; then exit "$log_rc"; fi
        exit "$diagnostic_rc"
    fi

    # Recover once from the broker's exact active-turn refusal, using the same
    # saved chat and unconsumed prompt. Never create a replacement chat or loop
    # on an interruption that fails to clear the active turn.
    if [ "$rc" -eq 2 ] && awk '
        { sub(/\r$/, "") }
        /^codex-cli: thread has active turn [^[:space:]]+; use --interrupt-pending$/ { active = 1 }
        END { exit !active }
    ' "$diagnostic_file"; then
        if [ "$active_recovery_attempted" = false ] &&
           [ -s "$state_file" ] && [ "$attempt" -lt "$max_attempts" ]; then
            active_recovery_attempted=true
            interrupt_args=(--interrupt-pending)
            new_chat=()
            printf '\nRecovering the active turn with --interrupt-pending in the same saved chat...\n' >&2
            continue
        fi
        printf '\nCannot automatically recover the active turn: recovery already attempted, saved state unavailable, or attempt limit reached.\n' >&2
        printf 'Logs and saved state are retained in: %s\n' "$run_dir" >&2
        exit "$rc"
    fi

    # This is the broker's definitive missing-thread diagnostic, not a generic
    # exit-2 failure or text quoted by the assistant. Never replace the chat here.
    if [ "$rc" -ne 0 ] && awk '
        { sub(/\r$/, "") }
        /^codex-cli: thread not found in this broker instance: .+; use --new$/ { missing = 1 }
        END { exit !missing }
    ' "$diagnostic_file"; then
        printf '\nSaved chat is unavailable; stopping without retrying (exit %s).\n' "$rc" >&2
        printf 'Logs and saved state are retained in: %s\n' "$run_dir" >&2
        printf 'After restoring access to the saved chat, resume this exact run:\n  bash %q --sprint %q --continue %q\n' \
            "$project_root/bin/sprint-finalize.sh" "$sprint" "$run_dir" >&2
        printf 'To deliberately start a replacement without --continue, review and reapply the instructions in %s first:\n  bash %q --sprint %q\n' \
            "$run_dir/prompt.txt" "$project_root/bin/sprint-finalize.sh" "$sprint" >&2
        exit "$rc"
    fi

    # Extract the final answer, excluding earlier progress messages.
    awk '
        {
            sub(/\r$/, "")
        }
        /^Sprint result:[[:space:]]*$/ {
            answer = ""
            found = 1
        }
        found {
            answer = answer $0 ORS
        }
        END {
            if (found) printf "%s", answer
        }
    ' "$output_file" > "$answer_file"

    final_line=$(awk '
        NF {
            sub(/\r$/, "")
            last = $0
        }
        END {
            print last
        }
    ' "$answer_file")

    if [ "$rc" -eq 0 ] &&
       [ "$final_line" = "Sprint status: COMPLETE" ]; then
        printf '\nSprint %s completed. Logs: %s\n' \
            "$sprint" "$run_dir" >&2
        exit 0
    fi

    printf '\nLast answer (process exit %s):\n\n' "$rc" >&2

    if [ -s "$answer_file" ]; then
        cat "$answer_file" >&2
    elif [ -s "$output_file" ]; then
        printf 'No marked final answer received. Last assistant output:\n' >&2
        tail -n 40 "$output_file" >&2
    else
        printf 'No assistant answer received; see terminal diagnostics.\n' >&2
    fi

    # Do not retry after interruption.
    case "$rc" in
        130|143)
            printf '\nInterrupted. Logs: %s\n' "$run_dir" >&2
            print_resume
            exit "$rc"
            ;;
    esac

    if [ "$attempt" -ge "$max_attempts" ]; then
        break
    fi

    # Resume the same chat once its saved state exists.
    if [ -s "$state_file" ]; then
        new_chat=()
    fi

    next_prompt=${retry_template//'${sprint}'/"$sprint"}
    next_prompt=${next_prompt//'${rc}'/"$rc"}
    next_prompt=${next_prompt//'${prompt}'/"$prompt"}

    printf '\nRetrying in the same chat...\n' >&2
done

printf '\nStopped after %s unsuccessful attempts. Logs: %s\n' \
    "$max_attempts" "$run_dir" >&2
exit 1
