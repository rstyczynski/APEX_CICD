# Explicit selected-stack replacement — Product Owner decision

## Authority and material decision

On 13 December 2026 the Product Owner requested: “replace --preserve-existing with --replacce” and specified that running the script with an existing stack must show its properties and the connection/password summary, informing the operator to use --replace for replacement. The correctly spelled public option is --replace. This supersedes the prior PBI-136/FR-26 implicit all-stack replacement and explicit-preservation CLI contract. No closed PLAN, BACKLOG, PROGRESS_BOARD or acceptance record is rewritten.

## Current behavior and source mapping

Without --replace, any surviving selected canonical container, transient installer/configuration container, volume, network or secret produces STACK_EXISTS. The report lists native resource kinds/names, container status/image/published ports, persistent-volume/secret distinctions, cached versions and the existing connection/password summary when available. Cached values are marked unverified, including their active/workspace flags; missing cache records are reported without inventing endpoint/password data. Native ownership cannot be inferred merely from this report. Exit is successful and no stack installation, cleanup, new passwords or native readiness check follows. Home lock/cache layout maintenance may still occur; the Foundation wrapper still prepares/checks its pinned local client cache before entering the adapter.

An absent selected name is created without a preservation flag. --replace discards and recreates only the selected --stack within its connection/lab; other stacks remain. Ownership, consumer, native-identity, capacity and port checks still apply before deletion. Partially deleted owned stacks retain their enumerated cleanup and guarded native force-removal path. A pending removal receipt must match the complete selected removal; a different pending selection is resumed through the original standalone cleanup. Removed --preserve-existing and --overwrite options are rejected, not destructive aliases. Standalone --all cleanup is unchanged and remains explicit.

Implementation: scripts/apex-lab.py parser/main, existing_stack_summary, connection_summary; Foundation and direct initialization wrappers. Native Podman remains authoritative. Version/credential/readiness proof still belongs to the existing native verify path. The current SRS FR-26 and architecture document this later PO contract; earlier source03960549 qualification is historical.

## Completed work and explicitly untested work

Implementation, updated focused unit/native fixture definitions, current manual/deck/walkthrough, shared prerequisite instructions and source review are complete. No unit, integration, regression, syntax/compile check or installer/native stack operation was executed at the Product Owner’s request. The definitions do not constitute passing evidence.

Not runtime-tested: absent-stack creation; existing/partial/foreign-stack informative output and non-mutation; missing/stale/custom cache hints; removed-option parsing; explicit --replace selection/deletion/recreation; unrelated-stack preservation; pending-cleanup receipt handling; custom-port/password-summary routing; recovery and capacity refusal under the revised selection contract. These limitations do not mark the delivered update or closed sprint incomplete, per the Product Owner’s explicit reporting instruction.

Presentation package/layout/import and render inspection concern only documentation. New gallery browser preview remains unavailable under the recorded file-URL policy restriction. No workaround or fabricated UI evidence is used. User-provided Desktop captures are retained with their original narrower evidence scope.
