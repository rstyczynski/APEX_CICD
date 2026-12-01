# E.21 requirement-to-evidence checklist

Current correction verification is pending. The historical verified entries below do not establish AC-2/3/8/10/12/13/17/19 for the corrected implementation. See the [resumed correction record](sprint_E.21_corrections.md) for current evidence and disposition.

## Authority and reading rule

All twenty numbered [PBI-089 acceptance criteria](../../BACKLOG.md#pbi-089-provide-apxtest-for-single-change-and-bulk-test-verification) are mandatory. [PLAN E.21](../../PLAN.md#sprint-e21---deliver-apxtest-cli-and-pr-evidence-validation) mandates new-code smoke/unit/integration and full regression at all three levels. The Product Owner execution instructions additionally require screenshots/gallery, readable chat archive, demonstration, PPTX, audits, commits and truthful recorded closure. [Local P9](../../RUPStrikesBack.patch/RUP_patch.md#p9-demonstrate-each-sprint-increment-at-handover) governs handover. This checklist distinguishes current results from remaining work. No stricter production/concurrency/browser requirement is invented.

## AC-01: One JavaScript utility family

Mandatory source: PBI-089 criterion 1. Status: VERIFIED within stated test scope. CLI/action share lib/core.cjs and lib/auth.cjs. A1 syntax/declaration checks and A2 27 synthetic contract cases pass. Actual Node/tool versions are in native manifests. Python is used only for repository test/archive/deck support, outside utility runtime. [Primary evidence](../../sprint-work/E.21/package.json).

## AC-02: Developer sequence and committed identity

Mandatory source: PBI-089 criterion 2. Status: VERIFIED within stated test scope. Native qualification exposes export, commit, apxTest run/verify, stage and PROJECT verify in order. Real local matrix accepts later README commit and rejects relevant changes. The utility performs no Git/application writes. Final release run 46700946640 passed, including actual committed exported-source testing before native staging. [Primary evidence](../../sprint-work/E.21/.github/workflows/native.yml).

## AC-03: Immutable change baseline

Mandatory source: PBI-089 criterion 3. Status: VERIFIED within stated test scope. Disposable-Git unit cases cover add/delete/rename/staged/unstaged/untracked and merge-base resolution. Real E5/E6-only explanations retain immutable candidate/base. Actual changed-base PR refusal is retained; new candidate is revalidated. [Primary evidence](tests/pr2-stale-base-merge.log).

## AC-04: Deterministic explanation

Mandatory source: PBI-089 criterion 4. Status: VERIFIED within stated test scope. Actual local E5/E6 explanation logs show matches, rule locations, deduplicated suites, dirty state and separate complete inputs. Explain performs no database access and explicitly disclaims assertion adequacy/native discovery. [Primary evidence](tests/regression-e21-matrix/e6-explain.log).

## AC-05: Explicit exclusions

Mandatory source: PBI-089 criterion 5. Status: VERIFIED within stated test scope. Pinned ignore implements Git-ignore syntax on tracked files. Synthetic Git cases establish exclusions, rule reporting, conflicts and no-tests-required semantics. Actual README evidence reuse is recorded. .testignore is documented as project policy. [Primary evidence](tests/regression-e21-matrix/readme-reuse.log).

## AC-06: Native composition and partial scope

Mandatory source: PBI-089 criterion 6. Status: VERIFIED within stated test scope. Native discovery finds two packages per API. E6 explicit suite/package/procedure runs execute real Oracle; incomplete package/single evidence is rejected for required e6. The full SQL annotations are in the manual. [Primary evidence](tests/manual-rehearsal/e6-single/evidence.json).

## AC-07: Selective command contract

Mandatory source: PBI-089 criterion 7. Status: VERIFIED within stated test scope. Real matrix records exact explain/change-based run and suite/package/test invocations. Manual rehearsal executes the E6 sequence with nine native cases and expected partial refusal. [Primary evidence](tests/manual-rehearsal.log).

## AC-08: Complete dependency scope

Mandatory source: PBI-089 criterion 8. Status: VERIFIED within stated test scope. Reviewed directory membership covers unchanged called packages, all DDL/permissions/constraints, APEX setup, tests/faults, runners/platform/tools/policy. Real stale/new/deleted scoped-path trials refuse evidence. This is declared scope, not automatic dependency inference. [Primary evidence](tests/regression-e21-matrix/matrix.json).

## AC-09: Approved policy and inventory

Mandatory source: PBI-089 criterion 9. Status: VERIFIED within stated test scope. Independent immutable policy prevents candidate self-approval. Unit cases exercise policy substitution/conflicting ignore rules; real native disabled/missing-package cases reject required acceptance. Six/nine are the approved current review floors, not permanent illustrative counts. [Primary evidence](tests/regression-e21-matrix/missing-package-refused.log).

## AC-10: Database/source match and isolation

Mandatory source: PBI-089 criterion 10. Status: VERIFIED within stated test scope. Real random-schema installation, actual definition digests before/after, declared APEX app812103 and scoped cleanup establish backend/context scope. Native prepared adapter binds package/source identity. Browser authentication and concurrency remain separate historical regression scopes. [Primary evidence](tests/authenticated-integration/evidence.json).

## AC-11: Manifest and native reports

Mandatory source: PBI-089 criterion 11. Status: VERIFIED within stated test scope. Success and both actual assertion failures retain manifests, native XML and execution logs with UUID/UTC/source/policy/inventory/outcomes/tool versions/source-match/cleanup. Digests bind reports and logs. No password or real business data is retained. [Primary evidence](tests/hosted-e5-failure/evidence.json).

## AC-12: Execution freshness and cleanup

Mandatory source: PBI-089 criterion 12. Status: VERIFIED within stated test scope. Real asynchronous source edit, unexplained database DDL and controlled fixture cleanup login failure all yield rejected evidence. Scoped recovery drops only recorded random users and verifies remaining count zero. [Primary evidence](tests/regression-e21-matrix/cleanup-recovered.log).

## AC-13: Shared verification

Mandatory source: PBI-089 criterion 13. Status: VERIFIED within stated test scope. Actual local run/verify and actual PR reusable-action steps call the same core. Relevant dependency changes, tampered JUnit and incomplete scopes are refused with nonzero status/rerun guidance. Synthetic unit checks cover exhaustive working-tree variants. [Primary evidence](tests/regression-e21-matrix/tampered-native-report.log).

## AC-14: Authenticated publisher

Mandatory source: PBI-089 criterion 14. Status: VERIFIED within stated test scope. Native GitHub OIDC/Sigstore bundle validates allowed workflow/run/controller/candidate using external trust. Actual five-cell equivalence includes a valid cryptographic certificate from an unauthorized workflow, which both interfaces reject. Local feedback remains distinct. [Primary evidence](tests/equivalence-run.json).

## AC-15: Bulk exact command contract

Mandatory source: PBI-089 criterion 15. Status: VERIFIED within stated test scope. Actual local manual rehearsal executes both agreed bulk commands with local RUNNER_TEMP. Native reports discover/run all six E5+nine E6 cases. Actual hosted bulk invokes identical logic and action. [Primary evidence](tests/manual-rehearsal/bulk-output/apxTest/evidence.json).

## AC-16: Current integration and release gates

Mandatory source: PBI-089 criterion 16. Status: VERIFIED within stated test scope. Integration proposed merge runs all 15 independent of selective feedback. Actual assertion failures prevent Testing, strict protections include admins, and changed-base ordinary merge is refused. Senior summary is in handover/PR records. Final release candidate 87b5722 passed its own fresh full-suite and native qualification run 46700946640. [Primary evidence](tests/hosted-ledger.json).

## AC-17: Native packaged migration qualification

Mandatory source: PBI-089 criterion 17. Status: VERIFIED within stated test scope. Native pilot46689778173 qualified actual export/stage/verify/release/package/deploy and full tests against fresh/upgrade/repeat with retained rows. Final release-bound run 46700946640 separately passed all native phases; [retained rows](tests/native-release/retained-after-final-tests.txt) and native phase manifests are authoritative for that candidate. [Primary evidence](../../sprint-work/E.21/.github/workflows/native.yml).

## AC-18: E6 behavioral and refusal demonstration

Mandatory source: PBI-089 criterion 18. Status: VERIFIED within stated test scope. Nine native cases cover expected pair/message/country/actor, invalid input, missing/wrong-app/mismatched/denied context, original-row duplicate preservation, second-write rollback preserving earlier work, and caller rollback. Real freshness/cleanup/tamper/inventory negatives plus native unauthorized publisher trial complete refusal coverage; final release run 46700946640 separately passed. [Primary evidence](tests/authenticated-integration/e6-junit.xml).

## AC-19: Reusable action and manual access

Mandatory source: PBI-089 criterion 19. Status: VERIFIED within stated test scope. Actual visible verifier-action steps run in PR and manual workflows. Contracts run 46696444785 establishes five CLI/action equivalent decisions, including four refusals. Manual selective E5/E6 and bulk resolve exact source identities. Sequencing stays native Actions. [Primary evidence](../../sprint-work/E.21/.github/workflows/contracts.yml).

## AC-20: E5/E6 selective and bulk matrix

Mandatory source: PBI-089 criterion 20. Status: VERIFIED within stated test scope. Native CLI matrix and hosted ledger retain genuine failing assertions for each API, corrections, E5-only/E6-only feedback/manual runs and mandatory combined integration. E5 six cases cover trim/blank/100/overlength/active/preservation. Final release candidate 87b5722 passed full native inventory and packaged-migration qualification. [Primary evidence](tests/hosted-ledger.json).

## Implementation choices, distinct from acceptance requirements

The particular JSON schema, six/nine reviewed inventory floors, two supported Node lines, random schema names, prepared application812103, separate publisher job, native GitHub attestations and companion browser/regression repository are elaborated choices. They implement the accepted behavior without becoming universal acceptance thresholds. Choices and their limits are in the accepted design. The initial static-key model and fourteen-test pilot reports are historical and superseded.

## Additional delivery requirements

All six final gates pass: new-code 1/1/1 manifest entries and full regression 20/22/30, with zero failed entries and no waived mandatory assertion. Actual native release candidate 87b5722 passes all fifteen tests, fresh installation, upgrade and repeat, with all forty complete retained rows. The normal protected release merge is e914c5a. [Selected gate receipts](tests/selected-gates.json) and [test record](sprint_E.21_tests.md) identify exact applicability.

Screenshots preserve real starting/failure/recovery/release states and native PowerPoint review. Chrome/Safari window-capture gaps are explicitly recorded; actual hosted Chromium supplies supported public UI observations and offline gallery verification. The archive uses supported native thread/read plus accessible persisted tool records, with timestamped matching readable views and exact coverage, truncation, lag and redactions. It is not claimed complete. The full SQL manual rehearsal and actual live CLI demonstration passed. Final handover quality and lifecycle/publication evidence are owned by the [handover](sprint_E.21_handover.md), [documentation audit](sprint_E.21_documentation_audit.md) and closure record.

## Resumed correction scope

The [resumed correction record](sprint_E.21_corrections.md) supersedes previous completion claims for committed-input and independent database-definition checks. Earlier receipts remain version-scoped; renewed verification and closure are pending.
