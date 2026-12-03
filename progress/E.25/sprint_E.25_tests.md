# E.25 test execution

## Reporting correction — 2026-12-03

**Combined native verification failed in both global modes and after restaging.** The mixed evidence-consumer passed because it checked reproducible failure evidence under PBI-099/PBI-100's original limitation alternatives. Its passing result is not a successful combined-delivery test. No mixed release was accepted, deployed or safely repeated; preservation of both contributions and cross-format conflict protection remain undemonstrated. The green APEXlang-only replay results are separate.

The [corrected completion report](sprint_E.25_completion_report.md#reporting-correction--2026-12-03) owns the reporting correction and [PBI-104](../../BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) owns stricter follow-up acceptance. Existing native errors alone do not establish technical impossibility; that exception now requires an explicit applicable Oracle documentation claim and reproducible evidence. Raw logs and test receipts below remain historical and unchanged; this edit does not rerun or turn a failed native check green.

## Current execution state

All ordered A3/B1/B2/B3 gates pass. Four new functions and three existing regression functions form the exact disjoint seven-function component; B2 freshly passes all 58 active cases, none skipped. [Quality receipt](tests/quality-gates.json) pins source, commands, actual timestamps, logs and hashes. A1/A2 are not selected by Test integration; no new pure product/support function needs a unit layer. Initial four new integration skeletons fail for missing evidence, as expected. Test is integration; no new pure product/support function warrants a new unit layer. Regression covers exact source/workflow/tool identity, all existing active verifier/definition/version/prepared/output contracts and actual current-candidate native provenance/retention. The [accepted design](sprint_E.25_design.md#testing-strategy) and exact disjoint [new](new_tests.manifest)/[existing](existing_tests.manifest) manifests own scope. No historical aggregate, subset, compiler-only or synthetic report is a candidate pass.

## Native mixed staging

The new mixed evidence consumer passes against the actual retained Git bundle. Classic and APEXlang independent native stages verify zero errors. Combined verify fails in both global modes and after native restaging; overlap adds a real stale payload-hash error. [Result](mixed-staging-result.md), [native receipt](tests/mixed-native-limitation.json) and [development assertions](tests/mixed-development-check.log) establish the allowed R99/R100 limitation outcome, without accepting or deploying a mixed release.

## BUG-1 actual hosted fault

Run 46970171898 executes all sixteen real Oracle cases with no failures/errors/disabled and a passing unchanged raw/authenticated report. The genuine native attestation/shared action accepts report authenticity and behavior. After actual private files/database are removed, the explicit controlled cleanup fault fails the upstream job; the new downstream needs.oracle.result guard fails and the workflow publishes Testing failure. Native branch protection refuses ordinary merge. [State](tests/hosted-cleanup-failure-state.json), [status](tests/cleanup-failure-pr-status.json), [merge refusal](tests/cleanup-failure-merge-refused.log), [trust](tests/trust.json) and the raw/authenticated/native artifacts under tests/hosted-cleanup-failure retain exact identities.

Automatic PR event run 46970178270 also executes and succeeds. It is an actual additional fresh setup, not hidden from cost accounting and not the separately requested post-failure clean dispatch. Fresh run 46972369559 passes all sixteen real cases, actual cleanup, native authentic verification and Testing success. Ordinary protected merge produces 585645d. Post-merge run 46974665639 separately passes all sixteen cases on that actual integrated revision, including complete native capture/definition checks and actual cleanup. Both native workflow paths keep their GitHub-visible steps; no script replaces sequencing or signs synthetic evidence.

## Actual browser and retained target checks

Owned E25PDB native deployment uses the fault run's exact native archive and changes the visible title/button/embedded process. It is a functional replay observation, not acceptance of a failed workflow. Actual browser E24_USER/PL request E25-UI-01 saves Hello APEXlang replay and one audit, repeating it reports ORA-20403, DE reports ORA-20402 with no denied request/audit. Independent Oracle assertions check exact business state and page identity. The first test literal containing an em dash failed its title predicate despite diagnostic DUMP showing correct stored AL32UTF8 bytes. The portable SQL assertion now uses UNISTR('\2014'); the original failure/diagnostic are retained. This changes the test literal, not application source or expected title.

[First native upgrade](tests/replay-first-upgrade.log) and [actual definition/retention check](tests/retention-first-upgrade.json) preserve source-independent DBMS_METADATA matching plus twenty exact newly seeded request/audit pairs and the browser-created pair. The final integrated archive is applied and repeated with zero new changesets (22 previously run), after the earlier actual two-changeset upgrade imported the same application payload. [Final exact Oracle rows/definitions](tests/retention-final.json), [repeat](tests/replay-final-repeat.log), [final native capture](tests/replay-final-capture.json) and [fresh browser assertions](tests/native-browser-final-assertions.log) pass. All 23 application file hashes match. [Gallery](screenshots/index.html) links actual starting/action/outcome/error/recovery captures to these records.

## Artifacts

[Red skeleton log](test_run_design_red.log), [mixed development check](tests/mixed-development-check.log), [browser assertion SQL](tests/browser-assertions.sql), [initial failed assertion](tests/native-browser-assertions-attempt1.log), [title diagnostic](tests/replay-title-diagnostic.log), [corrected browser assertions](tests/native-browser-assertions.log), [first upgrade](tests/replay-first-upgrade.log), [retention seed](tests/retention-seed.log) and [first retention result](tests/retention-first-upgrade.log). Final receipts: [merged-source state](tests/hosted-postmerge-release-state.json), [exact identities](tests/executions.json), [44 archive-member/source assertions](tests/native-development-check.log), [four-run costs](tests/hosted-costs.json), [final deployment](tests/replay-final-deploy.log), [final native export](tests/replay-final-capture.log), [source diff](tests/replay-source-diff.log), [presentation package/layout/import](tests/deck-validation-6.json), [native PowerPoint check](tests/native-powerpoint-review.md), [readable archive integrity](tests/archive-readable-check.json) and [gallery verification](tests/gallery-verification.md). Full raw/authenticated/native hosted artifacts remain under tests/hosted-cleanup-failure, tests/hosted-cleanup-success and tests/hosted-postmerge-release. Gate and rehearsal logs are indexed below after completion.

## Ordered quality gates

A3: PASS, 4 shell function(s), zero failed. [Actual log](test_run_A3_integration_20261202T214212Z.log).

B1: PASS, 1 shell function(s), zero failed. [Actual log](test_run_B1_smoke_20261202T214309Z.log).

B2: PASS, 1 shell function(s), zero failed. [Actual log](test_run_B2_unit_20261202T214316Z.log). B2 includes 58 freshly executed existing cases.

B3: PASS, 1 shell function(s), zero failed. [Actual log](test_run_B3_integration_20261202T214410Z.log).

[Exact coverage union](tests/coverage-union.json), [complete log paths](tests/log-index.md), [walkthrough rehearsal](tests/walkthrough-rehearsal.log), [privacy scan](tests/privacy-audit.json) and [relative links](tests/local-links.json) retain supporting checks. The final doc-only reconciliation repeats the affected handover consumer; unchanged Oracle/algorithm gates are not duplicated.

[Final document/status/cost handover recheck](tests/handover-final-recheck.log), [final 26-slide visual receipt](tests/final-slide-review.json), [current package/layout/import](tests/deck-validation-6.json) and [notes/native layout structure](tests/presentation-structure.json) pass after canonical closure reflection. No app, controller, policy or native artifact changes invalidate earlier complete gates.

[Publication/archive handover recheck](tests/handover-publication-recheck.log) passes after the sixth supported snapshot and [observed origin closure publication](tests/publication.json). Full exact native/algorithm gates remain unchanged and passing.
