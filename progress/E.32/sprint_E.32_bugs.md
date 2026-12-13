# E.32 folded-in defects and operational failures

## BUG-199: SQLcl cask executable discovery assumes the command is sql

Item: PBI-137. Severity: high. Status: native fix verified on the current candidate; overall PBI/visual acceptance remains open.

Symptom: the initial native latest-stable setup completed Homebrew’s SQLcl cask but its final probe refused `/opt/homebrew/bin/sql` as unavailable. [Original run](tests/dev-latest.log) and [snapshot](tests/dev-latest.json) retain the refusal.

Root cause: the native cask exposes `sqlcl`, pointing at the vendor payload’s `sqlcl/bin/sql`; the initial adapter assumed a prefix/bin/sql link.

Fix: resolve the native cask’s actual `sqlcl` target to its vendor `bin/sql` executable. Environment export then adds that real native bin directory, making the lesson’s sql command available without a custom shim/package manager. [Source](../../scripts/foundation.py).

Verification: actual [native retry](tests/dev-latest-retry.log) reports SQLcl26.3.2.0 build26.3.2.330.1443 at the native cask payload path; [E.29 check](tests/dev-readiness.log) selects the separate qualified25.4.1.0/build25.4.1.022.0618. Current A2 and native A3 requalification pass; independent construction corrections are verified. No PBI completion is inferred from this development retry.

ID audit: highest previously issued ID198 was checked across root registers, sprint bug logs and their available Git history in both original and isolated repositories before allocating199.

## Native Homebrew dependency-link conflict

The original setup also reports `Could not symlink include/libkrun.h` because a native libkrun-efi installation owns that link. Homebrew installed the updated Podman client but returned nonzero for the dependency link. The adapter correctly refused to save configuration. It did not unlink/overwrite the existing virtualization helper or start/reset a VM. The native retry recognized installed current packages and passed actual client probes. Subsequent read-only use of the existing apex-cicd VM succeeds. This does not qualify creating a new VM with the conflicting helper; the learner retains native Homebrew diagnostics and must explicitly resolve such a host conflict before that separate operation.

## UI access failure

[Capture gap](screenshots/capture-gap.md) records failed app reacquisition, CUA reset, IAB and native Chrome attempts. It is an evidenced external access dependency for visual/print checks, not a reason to stop independent functional or document work.

## BUG-200: Read-only installation token falsely refused by repository-role flag

Item: PBI-138. Status: corrected source independently reviewed; current A2/native A3/hosted qualification pass. ID200 follows the cross-register maximum199 audit.

Actual hosted run49122490375 used a contents:read token: native Git HTTPS succeeded, but repository metadata exposed permissions.pull=false and the adapter falsely refused review before its dependent operation. [Original failure log](tests/readonly-review-initial-failure.log). The correction reads the native Git-reference endpoint to establish content-read capability when the repository-role flag is absent/false. [GitHub endpoint contract](https://docs.github.com/en/rest/git/refs#get-a-reference) requires Contents:read. It validates response shapes and exact object IDs and preserves separate Git HTTPS diagnostics. Independent construction review additionally required actual selected PR/diff/check-run visibility for E.28; explicit --review-pr now supplies that target. A contents-only token must still refuse PR review; a token with contents/pull-requests/checks read scopes must pass review and refuse publication. No write permission or hidden push is introduced. Unit malformed-response/read-visibility controls and source-bound hosted receipts accompany the correction; final current candidate receipts are linked in the test record; actual UI acceptance remains open.

## BUG-201: Per-string chat redaction can leave sibling browser metadata

**Item:** PBI-138 delivery evidence, PO chat archive requirement R11.
**Severity:** high.
**Status:** fixed in reviewed working candidate; full sprint/UI acceptance remains pending.

Symptom: documentation/privacy review R3-H1 found that the native API and persisted export paths could retain response sibling metadata/context after redacting only a matching text field. The initial preview was still uncommitted; whole unverified result privacy was not established by keyword filtering.

Root cause: native API filtering operated on individual strings, and persisted whole-result suppression depended on known page/text markers. Unfamiliar labels or sibling fields could escape that boundary.

Fix: archive_privacy.py supplies one whole-result boundary used by both paths. Unreviewed CUA results/context/attachments are removed together; request identity, safe arguments, status and chronology remain. Seven specifically reviewed historical failure result identities remain available through an explicit policy. The uncommitted preview and corresponding tool views were sanitized at verified response/record boundaries before versioning, with an explicit note. No committed historical snapshot or conversation message was rewritten.

Verification: [two isolated negative/positive methods](tests/archive-privacy-boundary.log) pass unknown-label, sibling structured/metadata/attachment/error/context, reviewed-result/non-CUA and call/timestamp controls. Actual corrected exports verify49 complete native and49 persisted redactions plus seven retained reviewed native failures. [Independent round4](sprint_E.32_documentation_review-4.md) verifies both representations and the repaired preview. This is archival privacy qualification, not live UI/report/print qualification.

ID audit: highest current root/sprint register ID200 was checked in both original and isolated checkouts; available Git history for those registers contains no prior BUG-201 issuance. The correction stays within the current sprint's mandatory delivery-evidence privacy scope.
