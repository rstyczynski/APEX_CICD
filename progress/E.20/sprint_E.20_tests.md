# E.20 verification

Status: PASS. All six required gate categories pass with no deferred failure.

## New test scope

SM-20 checks source/workflow syntax, disjoint declarations and the qualified native guard. UT-20 uses synthetic valid/invalid evidence to test disjointness, completeness, A/C selection, original stage identity fields, retention and zero-work repeat requirements. It establishes no database behavior. IT-20 revalidates real hosted run/source receipts, exact tested native migration bytes, unchanged feature branches, actual author/target APEX observations, preserved original A/C stage bytes in numbered release, absent B stage, equal retained-data snapshots and zero new repeat migrations. The [checklist](sprint_E.20_checklist.md) maps acceptance to underlying observations.

## Observed native and browser behavior

Baseline export captures three real tables and three applications. Native baseline verify reports Errors: 0 with one expected no-soft-object warning. Baseline release/deploy installs six changesets. Real Chrome password login and database-backed rendering pass for all author baseline/current views and all three target baseline views. Linked worktrees omit native table migration output and native verify refuses them; ordinary clone staging passes with actual nonempty ALTER TABLE scripts. Full combined comparison against main exposes a verification limitation associated with the comparison context (root cause unproven); diagnostic duplicate restaging is rejected before deployment, and scoped native graph verification passes. The [bug record](sprint_E.20_bugs.md) and [design refinement](sprint_E.20_design.md#combined-verification-scope-refinement) describe the exact accepted verification scope.

## Hosted feature tests

Initial A/B/C runs fail because SERVEROUTPUT was enabled before switching PDB. The PL/SQL assertion block completed but the required explicit marker was missing. The correction moves only that setup command; native feature source, migrations and assertions are unchanged. Corrected real runs A 46608027075, B 46608042807 and C 46608058773 pass. Their source/run receipts and exact native migrations are retained under tests/pipeline-A, pipeline-B and pipeline-C. Hosted database/query tests and actual prepared-host browser behavior are separate evidence and are not conflated.

## Artifacts

Every direct native invocation writes its exact captured output under tests using its operation label. [Initial red unit test](tests/red-unit.log), [native baseline install](tests/baseline-install.log), [normal-clone A staging](tests/author-a-clone-stage.log), [normal-clone B staging](tests/author-b-clone-stage.log), [normal-clone C staging](tests/author-c-clone-stage.log), [failed combined comparison](tests/selected-verify.log), [rejected diagnostic restage](tests/selected-stage-verify.log) and [scoped native graph verification](tests/selected-graph-verify.log) are retained. The gate ledger below lists every timestamped gate log.

## First full integration attempt and retry

The first B3 full integration runs 29 entries with 28 passing. Its one failure is the E.18 reader's real historical-artifact download receiving HTTP 503, “Egress is over the account limit.” The exact error and traceback remain in [the first B3 log](test_run_B3_integration_20261201_080427.log), with signed query authentication redacted. No failing application assertion is reclassified as a pass. A focused diagnostic retry successfully downloads and validates all four original E.18 cells; the complete unfiltered B3 retry passes all 29 entries. The source and test selection are unchanged. Historical generated outputs are retained under tests/regression-replay and pre-run historical bytes are restored, with receipts.

## Final explicit runtime qualification

Final independent feature runs A 46608027075, B 46608042807 and C 46608058773 pass with explicit setup-node and Node 22.23.5. The final main hosted-regression workflow uses explicit setup-python with Python 3.12. Earlier passing implicit-runtime receipts are historical under tests/prior-runtime. A1, A3 and full B1 are rerun after the workflow correction, passing 1/1, 1/1 and 19/19. Unit source is unchanged; A2 and B2 remain applicable. Current source applicability checks prove identical selected table/application/distribution paths against final A/C feature revisions and unchanged B work.

## Final gate ledger

Test: smoke, unit, integration. Regression: smoke, unit, integration. Regression scope: full suite, no component filter. A1/A2/A3 each pass 1/1 manifest entry; B1 passes 19/19, B2 passes 21/21 and B3 retry passes 29/29. Counts are manifest entries, not unique user scenarios or assertion counts. B3 has one complete retry after the preserved 28/29 download failure; the focused diagnostic is additional evidence, not the regression gate. No flaky test is deferred.

New gates ran with `bash tests/run.sh --<suite> --new-only progress/E.20/new_tests.manifest`; full gates used `bash tests/run.sh --<suite>`. Exact commands appear at the beginning of each log. The final explicit-setup A1/A3/B1 reruns requalify changed workflow/receipt input. A2/B2 test code and contracts were unchanged after their successful execution, so they are not represented as fresh reruns.

Full B3 supplied the following explicit immutable prior-experiment inputs and sprint-owned fresh execution repository:

```bash
E16_RUN_ID=45810907563 E17_RUN_ID=45828709006 \
E18_RUN_IDS='45846143379 45846150456 45848134832 45848140354' \
E19_NATIVE_RUN=45874462191 E19_MATRIX_RUN=45874631585 \
E19_TIMING_RUN=45874775525 HOSTED_ORACLE_REPO=rstyczynski/APEX_CICD_E.20 \
python3 progress/E.20/run_gate.py B3_integration_retry1 --integration
```

This whole command was executed. Earlier hosted provenance/capacity/action experiments are revalidated from their actual immutable run/artifact records, not relabeled fresh experiments. Historical local Oracle migration/recovery scenarios execute again on their owned fixture. The fresh hosted Oracle run is [46609787666](https://github.com/rstyczynski/APEX_CICD_E.20/actions/runs/46609787666) at 4419fa606aaeb2f9210e3fb2efcca5c147554098, with explicit Python setup, real application-user SQL/private sentinel denial and HTTP 403 publication rejection. E.20's own three feature pipelines, author/target native/browser operations and repeat are independently real executions.

The full gate additionally verifies source stability and private-input cleanup. Its wrapper retains 220 new/changed historical generated outputs under E.20 and restores all 6,170 historical pre-run files byte-for-byte; see [restoration receipt](tests/regression-replay/B3_integration_retry1-20261201_082809/restoration-receipt.txt) and [file index](tests/regression-replay/B3_integration_retry1-20261201_082809/index.json). No old sprint source/evidence remains modified. The append-only log preservation concurrency incident and exact retained chunks are documented in the bug record; functional test inputs and assertions were unchanged.

## Timestamped gate artifacts

- [test_run_A1_smoke_20261201_080000.log](test_run_A1_smoke_20261201_080000.log) — PASS.
- [test_run_A1_smoke_final_setup_20261201_083851.log](test_run_A1_smoke_final_setup_20261201_083851.log) — PASS.
- [test_run_A2_unit_20261201_080002.log](test_run_A2_unit_20261201_080002.log) — PASS.
- [test_run_A3_integration_20261201_080022.log](test_run_A3_integration_20261201_080022.log) — PASS.
- [test_run_A3_integration_final_setup_20261201_084122.log](test_run_A3_integration_final_setup_20261201_084122.log) — PASS.
- [test_run_B1_smoke_20261201_080330.log](test_run_B1_smoke_20261201_080330.log) — PASS.
- [test_run_B1_smoke_final_setup_20261201_083854.log](test_run_B1_smoke_final_setup_20261201_083854.log) — PASS.
- [test_run_B2_unit_20261201_080339.log](test_run_B2_unit_20261201_080339.log) — PASS.
- [test_run_B3_integration_20261201_080427.log](test_run_B3_integration_20261201_080427.log) — FAIL (retained; corrected/retried).
- [test_run_B3_integration_retry1_20261201_082809.log](test_run_B3_integration_retry1_20261201_082809.log) — PASS.
- [test_run_diagnostic_E18_download_20261201_082642.log](test_run_diagnostic_E18_download_20261201_082642.log) — PASS.

Additional checks: E.20 Python AST and Node syntax checks pass; workflow syntax is exercised by smoke; native archive/vendor-file qualification passes. The [handover verifier](verify_handover.py) checks local relative targets/anchors, full SQL disclosures, indexed captures and escaped script-free transcript/gallery HTML. Actual browser navigation and full-size screenshot/slide inspection remain separately scoped in [gallery verification](tests/gallery-verification.md) and [slide verification](tests/slide-verification.md). Privacy scanning checks the generated private values without printing them. The final audit records the applicable results and current deck receipt.
