# E.21 requirement-to-evidence checklist

Current source/controller is e79a355e42352f3b9a98b3a161ba5ebd96b4388b. Entries below distinguish current execution from reused, explicitly source-qualified historical behavior. The [correction record](sprint_E.21_corrections.md) explains both reported defects and the additional reproduced source-boundary case.

## Authority and reading rule

All twenty numbered [PBI-089 acceptance criteria](../../BACKLOG.md#pbi-089-provide-apxtest-for-single-change-and-bulk-test-verification) are mandatory. [PLAN E.21](../../PLAN.md#sprint-e21---deliver-apxtest-cli-and-pr-evidence-validation) mandates new-code smoke/unit/integration and full regression at all three levels. The Product Owner execution instructions additionally require screenshots/gallery, readable chat archive, demonstration, PPTX, audits, commits and truthful recorded closure. [Local P9](../../RUPStrikesBack.patch/RUP_patch.md#p9-demonstrate-each-sprint-increment-at-handover) governs handover. This checklist distinguishes current results from remaining work. No stricter production/concurrency/browser requirement is invented.

## AC-01: One JavaScript utility family

Mandatory source: PBI-089 criterion 1. Current status: VERIFIED within stated test scope. The shared JavaScript CLI/action runtime has no Python/AI dependency. All 40 contracts pass on both supported hosted Node 24/26; the unrelated historical Python assets remain outside utility runtime. [Primary evidence](tests/node-contracts-directory/).

## AC-02: Developer sequence and committed identity

Mandatory source: PBI-089 criterion 2. Current status: VERIFIED within stated test scope. The current native workflow tests committed export before native staging. Exact Git-tree/index/worktree path, mode and byte checks reject both hidden-index flags. The actual corrected guide refuses hidden edits without creating output or changing Git state, then accepts restoration and an unrelated README commit. [Primary evidence](tests/directory-guide-rehearsal.log).

## AC-03: Immutable change baseline

Mandatory source: PBI-089 criterion 3. Current status: VERIFIED within stated test scope. The 40 contracts exercise immutable candidate/base, tracked membership, index-only and hidden edits. Current real selective explanations record candidate/base; original changed-base PR refusal remains historical proof of the unchanged native protection contract. [Primary evidence](test_run_A2_unit_directory_final_20261201_214945.log).

## AC-04: Deterministic explanation

Mandatory source: PBI-089 criterion 4. Current status: VERIFIED within stated test scope. Current actual E5/E6-only explanations show deterministic matches, rule locations, deduplicated suites, dirty state and complete input membership. Explain performs no database access and does not claim assertion adequacy.  [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/e6-explain.log).

## AC-05: Explicit exclusions

Mandatory source: PBI-089 criterion 5. Current status: VERIFIED within stated test scope. Reviewed .testignore and immutable policy retain explicit exclusion/conflict behavior. Current contracts cover conflicts/no-tests-required; current real README-only reuse succeeds without weakening relevant-input checks. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/readme-reuse.log).

## AC-06: Native composition and partial scope

Mandatory source: PBI-089 criterion 6. Current status: VERIFIED within stated test scope. Native Oracle discovery finds two test packages per API. Current real package/procedure selections execute; their incomplete evidence is rejected for the required E6 suite. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/package-incomplete.log).

## AC-07: Selective command contract

Mandatory source: PBI-089 criterion 7. Current status: VERIFIED within stated test scope. Current real change-based, suite, package and procedure commands execute against Oracle. The walkthrough retains full SQL annotations and invocation syntax. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/matrix.json).

## AC-08: Complete dependency scope

Mandatory source: PBI-089 criterion 8. Current status: VERIFIED within stated test scope. Committed input snapshots include declared dependency membership and modes, not only changed-file summaries. Current real changes to dependency, schema, tests, fixtures, runner, context and policy-related inputs, plus new/deleted paths, are refused. This remains declared dependency scope, not automatic inference. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/matrix.json).

## AC-09: Approved policy and inventory

Mandatory source: PBI-089 criterion 9. Current status: VERIFIED within stated test scope. The independent policy revision cannot be self-approved by candidate edits. Native discovery verifies reviewed6/9 inventories; real disabled/missing-package cases are refused. Inventory floors are reviewed choices, not universal constants. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/missing-package-refused.log).

## AC-10: Database/source match and isolation

Mandatory source: PBI-089 criterion 10. Current status: VERIFIED within stated test scope. Expected Oracle definitions are frozen from separately rebuilt committed-source reference schemas. Native DBMS_METADATA covers constraints/defaults/keys/indexes/triggers and outgoing object/column grants. Eighteen real DDL challenges preserve package bodies and column names/types while being refused; restoring definitions recovers. Separate before/after/cleanup comparisons retain execution stability semantics. [Primary evidence](tests/corrected-native-release/definition-challenges/receipt.json).

## AC-11: Manifest and native reports

Mandatory source: PBI-089 criterion 11. Current status: VERIFIED within stated test scope. Current native success and actual assertion failures retain UUID/UTC/source/policy/inventory, complete native reports, hashes, tools, match and cleanup results. Actual authentication additionally binds the hosted publisher; secrets are excluded. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/bulk/evidence.json).

## AC-12: Execution freshness and cleanup

Mandatory source: PBI-089 criterion 12. Current status: VERIFIED within stated test scope. Current real input-race, unexplained definition change and controlled cleanup failure yield rejected evidence. Scoped recovery verifies zero owned users; pre-test definition mismatch performs no test-install/cleanup writes. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/cleanup-recovered.log).

## AC-13: Shared verification

Mandatory source: PBI-089 criterion 13. Current status: VERIFIED within stated test scope. The action and CLI share the same source-snapshot, completeness, freshness and authentication implementation. Current actual five-cell hosted matrix46736229779 passes equivalent decisions; hidden-index contracts assert the specific committed-source mismatch. [Primary evidence](tests/directory-action-contracts.json).

## AC-14: Authenticated publisher

Mandatory source: PBI-089 criterion 14. Current status: VERIFIED within stated test scope. Current authenticated native release 46755497213 binds exact candidate/controller/workflow/run using GitHub OIDC/Sigstore and independently configured trust. Five-cell contracts include cryptographically valid wrong-workflow publication and reject it through both interfaces. [Primary evidence](tests/directory-action-contracts.log).

## AC-15: Bulk exact command contract

Mandatory source: PBI-089 criterion 15. Current status: VERIFIED within stated test scope. Current real bulk run discovers and executes all 6+9 tests, and its recorded evidence verifies. The corrected guide rehearses this exact CLI contract; original manual also preserves the two agreed RUNNER_TEMP bulk forms. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/bulk/evidence.json).

## AC-16: Current integration and release gates

Mandatory source: PBI-089 criterion 16. Current status: VERIFIED. Actual integration PR 9 passes run 46753182369 and merges normally as f15c4b4. Actual release PR 10 independently binds candidate 5bc61d27 and passes all three jobs in 46755497213, with fresh complete bulk, native migrations and the shared authenticated verifier. Both branches retain strict, administrator-enforced Testing protection. Ordinary protected merge a58e122 matches the recorded head; all four Git trees and the 39-file source mirror match. [Integration receipt](tests/directory-pr9-merged.json), [release run](tests/directory-release-run.json).

## AC-17: Native packaged migration qualification

Mandatory source: PBI-089 criterion 17. Current status: VERIFIED within stated test scope. Current real SQLcl PROJECT 25.4.1.0/build 25.4.1.022.0618 owns visible export/stage/verify/release/package/deploy. Fresh, previous-release upgrade and repeat each pass 15 tests; upgrade/repeat preserve 40 complete synthetic rows. Independent source references and retained/native archive checks are separate from PL/SQL unit results. [Primary evidence](tests/directory-native-release/retained-after-final-tests.txt).

## AC-18: E6 behavioral and refusal demonstration

Mandatory source: PBI-089 criterion 18. Current status: VERIFIED within stated test scope. The current nine-case E6 suite covers required behavior, APEX-context refusals and transaction preservation. The real local matrix re-executes assertion failure/recovery, relevant dependency/membership/report/inventory/cleanup negatives. Existing two-session concurrency remains separately replayed historical regression scope. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/e6-selective/e6-junit.xml).

## AC-19: Reusable action and manual access

Mandatory source: PBI-089 criterion 19. Current status: VERIFIED. Actual reusable-action steps pass on current integration 46753182369, release 46755497213 and developer bulk 46753183637. The current CLI/action matrix46759478454 passes all five cases, separately challenging valid/stale/tampered/incomplete/unauthorized evidence. Branch selection alone grants no PR authority. [Current developer receipt](tests/directory-manual-run.json), [current release receipt](tests/directory-release-run.json).

## AC-20: E5/E6 selective and bulk matrix

Mandatory source: PBI-089 criterion 20. Current status: VERIFIED within stated test scope. Current real local matrix re-executes E5-only, E6-only and combined bulk, genuine failing assertions for each API, nonzero verification and corrected recovery. Original hosted selective/failing PR/manual receipts retain their unchanged-workflow applicability; current integration and release execute all required suites. Historical E5/E6 evidence is restored byte-for-byte. [Primary evidence](tests/directory-final-matrix/run-lO54D7Wk/matrix.json).

## Implementation choices, distinct from acceptance requirements

The particular JSON schema, six/nine reviewed inventory floors, two supported Node lines, random schema names, prepared application812103, separate publisher job, native GitHub attestations and companion browser/regression repository are elaborated choices. They implement the accepted behavior without becoming universal acceptance thresholds. Choices and their limits are in the accepted design. The initial static-key model and fourteen-test pilot reports are historical and superseded.

## Additional delivery requirements

All six current-source gates pass: new-code1/1/1 manifest entries and full regression20/22/30, with zero failed entries and no waived mandatory assertion. Actual native release candidate 5bc61d27 passes fifteen tests after fresh installation, upgrade and repeat, with all forty complete retained rows. [Current gates](tests/directory-selected-gates.json) and [native audit](tests/directory-native-audit.json) identify exact applicability. The supported committed source modes 100644/100755 and refusal of scoped symlinks are implementation choices; no requirement mandates link support.

Screenshots preserve real starting/failure/recovery/release states and native PowerPoint review. Native browser capture gaps are explicitly recorded; hosted Chromium supplies actual public UI observations and offline gallery verification. The archive uses supported native thread/read plus accessible persisted tool records, with timestamped matching readable views and exact coverage, truncation, lag and redactions. It is not claimed complete. The current live CLI and full operating command rehearsal pass where attributed. Final handover quality, verified30-capture gallery/43-slide inspection and lifecycle/publication evidence are owned by the [handover](sprint_E.21_handover.md), [documentation audit](sprint_E.21_documentation_audit.md) and [closure](sprint_E.21_closure.md); final checks and delegated acceptance pass, with recorded closure handled by its canonical procedure.
