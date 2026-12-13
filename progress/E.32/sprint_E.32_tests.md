# E.32 functional and quality verification

Construction review passed after five rounds. Formal A2 passes; A3 native selector passes and A3 delivery fails on the explicitly missing actual UI observations. Regression:none is explicit PLAN/PO scope, not an omitted completion gate. [Design/test specification](sprint_E.32_design.md#test-specification) owns the exact selectors; [requirements](sprint_E.32_requirements_evidence.md) owns acceptance coverage.

## Development observations

The unit selectors currently execute nineteen focused methods and pass. Doubles qualify selection/privacy/refusal/report contracts, not installation or live readiness. The skeleton RED log preserves the expected initial failures. The original native setup refused after Homebrew’s Podman dependency-link conflict and wrong SQLcl executable discovery; the fixed native retry passes all seven actual clients. Separate pinned vendor setup and compatible retained tools pass. A live E.29 check confirms selected project/client/Java, real GitHub and Git HTTPS, actual owned VM/container/port/network/pool binding, Oracle identity/version, APEX registry/workspace/ordinary user and ORDS/static response. These observations are dated/candidate-specific development evidence; no historical E.31 pass attests this code.

The first hosted read-token workflow run is real native macOS and confirms a contents:read token refuses publication before any push/reset/deploy while actual Git HTTPS succeeds. The source-bound final candidate run [49123086806](https://github.com/rstyczynski/APEX_CICD_E.32/actions/runs/49123086806) passes on companion17dff0380da3f78acebeb7376d93153aa87cda56. The same limited token passes actual PR1 metadata/diff/check-run visibility with contents/pull-requests/checks read scopes and refuses publication. A separate contents-only token passes content/Git but refuses PR access. Its downloaded permission-denial snapshot and [source binding](tests/readonly-token-current/source-binding.json) prove actual API success with write=false alongside successful selected Git HTTPS; an outage cannot satisfy the shared assertion.

## Formal quality gates

A2 unit passes both selectors, nineteen methods, zero failures: [timestamped log](test_run_A2_unit_20261213_144244.log). Candidate base7140ac0e318b1a2139c5bc0a0d4223146e102c7c plus the independently reviewed PR-access/source corrections; product blob equals fixed companion candidate17dff0380da3f78acebeb7376d93153aa87cda56.

A3 actual command `bash tests/run.sh --integration --new-only progress/E.32/new_tests.manifest` exits1: [timestamped log](test_run_A3_integration_20261213_144323.log). One of two selectors passes. The native selector completes every assertion including E.29/E.30 real next checks. The delivery selector resolves local links and finds all required deliverables, then fails exactly because actual browser/print/VS Code/gallery/archive visual observations are unavailable. This is an open mandatory acceptance gate, not a product-code pass or an integration waiver. No A1 or B gates selected; regression:none remains explicit PO/PLAN scope. No repeated costly native run is needed for evidence-only edits; changed product/native inputs repeat affected qualification.

## Native coverage and limits

The [source-bound native receipt](tests/native-latest.json) identifies SHA256038971395afca4f59ea757c3e2ccf8180370f7349516d713e109d0f1cd7991bd and [per-scenario artifacts](tests/native-20261213T144323888738Z/receipt.json). Actual latest stable setup, explicit pinned/retained paths, unavailable version preserving config, correct E.29/E.30 clients and Oracle/APEX/ORDS pass. Wrong SQLcl, wrong Java, native ORA-20440 wrong database, wrong PDB, crossed ORDS, API-success/Git-failure, hosted insufficient publish authority, no-HTML/regeneration and stale/missing handoff refusals pass with expected nonzero status. Fresh minimal-PATH Bash executes the real next E.29/E.30 tool scripts and resolves each command to the selected executable identity. Before/after container identity/state, application/user counts, the named ordinary workspace account fingerprint and private password-file bytes are unchanged.

The native environment is the prepared Apple Silicon Mac with explicit home private inputs and an existing owned stack. It does not prove a clean OS image, two simultaneously active native same-name stacks, every database row, new-VM creation, interactive print or browser usability. Two-record crossed-instance isolation is separately a unit contract. No SQLcl PROJECT mutation, push, app reset, database creation/replacement/deletion or password rotation is performed by readiness. The hosted workflow push is separate authorized test-fixture publication.

## Visual and handover checks

Two actual isolated VS Code window captures are retained. The capture host subsequently failed; resetting/reacquiring native app and both browser routes did not restore it. Report HTML/print, subsequent terminal/refusal/recovery, gallery/archive browser navigation and final supplied slide inspection remain required. Static markup/source checks cannot stand in for these observations. [Capture gap](screenshots/capture-gap.md).

## Artifacts

[Expected skeleton failures](tests/design-red.log), [initial native setup](tests/dev-latest.log), [failed snapshot](tests/dev-latest.json), [native retry](tests/dev-latest-retry.log), [retry snapshot](tests/dev-latest-retry.json), [qualified vendor setup](tests/dev-qualified.log), [retained compatible paths](tests/dev-retained.log), [real E.29 readiness](tests/dev-readiness.log), [readiness snapshot](tests/dev-readiness.json), [first hosted read-token log](tests/readonly-token.log), [screenshot index](screenshots/index.md). Current gate logs and receipts are linked above; the remaining acceptance audit is [here](sprint_E.32_acceptance_remaining.md).

## Requalification history

Initial formal A2/A3 at142614/142942 and the143554 recheck remain historical logs. Independent quality review found one-record unit evidence and missing same-token review authority; both were corrected. Expanded hosted review reproduced BUG-200, then construction rounds4–5 verified actual PR access and malformed-response handling. The current formal A2/A3 above requalify that changed source; no obsolete receipt substitutes for them. Current source-tag bootstrap and exact no-clobber learner descriptor checks are [acquisition](tests/acquisition-binding-v2.json) and [descriptor](tests/descriptor-no-clobber.json).

## Same-chat continuation recheck

The [2026-12-13 continuation](sprint_E.32_continuation_20261213T1453.md) verifies the unchanged current product hash against both qualified native/hosted receipts. It reruns only the affected approved delivery selector: [timestamped A3 delivery log](test_run_A3_integration_delivery_20261213_145327.log), actual exit1 at the missing genuine UI observations after static checks. Fresh VS Code/native Chrome/IAB attempts confirm that the external window/browser host is still unavailable. No passing native test or prior process exit closes that mandatory gate. No product changes trigger a repeated A2/native acceptance or excluded regression.

## Sixth-continuation archival privacy verification

Native Safari partially recovered, but the attempted report navigation and subsequent window selection were blocked by reported concurrent user changes; no report/print/gallery/archive or new capture passed. The [dated continuation](sprint_E.32_continuation_20261213T1453.md) and handover identify an undisturbed authorized task window as the pending prerequisite, with no inference from the unanswered availability question.

The changed archival helper received a separate focused check: [two privacy-boundary methods](tests/archive-privacy-boundary.log) pass synthetic unknown-label/sibling-metadata/attachment/error/context negatives and reviewed/non-CUA positives. Actual current native and persisted exports each contain49 complete unreviewed response-unit redactions, with seven reviewed native failures retained. [Independent documentation/privacy round4](sprint_E.32_documentation_review-4.md) verifies both representations, the uncommitted preview repair and current operating-record wording. These checks do not increase the nineteen-method product A2 count or qualify any missing live UI behavior. No core product/native input changed, and excluded regression remains excluded.
