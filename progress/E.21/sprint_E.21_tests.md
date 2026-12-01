# E.21 test execution

## Current final-gate status

All six final gates pass current sources: new-code A1/A2/A3 and full-regression B1/B2/B3. Final selected logs are listed below. No earlier pilot or partial regression authorizes closure. The utility code is controller 060787f; the assembled API source mirror and final local matrix use594eaab. Actual release candidate 87b5722 contains the same relevant assembled file bytes, with fresh independently authenticated native run 46700946640. Whole-repository commit identity alone is not used as a staleness test.

### A1_smoke

PASS: [test_run_A1_smoke_release_20261201_172937.log](test_run_A1_smoke_release_20261201_172937.log). 1 manifest entries, 0 failed.

### A2_unit

PASS: [test_run_A2_unit_release_20261201_172946.log](test_run_A2_unit_release_20261201_172946.log). 1 manifest entries, 0 failed.

### A3_integration

PASS: [test_run_A3_integration_release_20261201_173221.log](test_run_A3_integration_release_20261201_173221.log). 1 manifest entries, 0 failed.

### B1_smoke

PASS: [test_run_B1_smoke_release_20261201_173425.log](test_run_B1_smoke_release_20261201_173425.log). 20 manifest entries, 0 failed.

### B2_unit

PASS: [test_run_B2_unit_release_20261201_173443.log](test_run_B2_unit_release_20261201_173443.log). 22 manifest entries, 0 failed.

### B3_integration

PASS: [test_run_B3_integration_release_20261201_173608.log](test_run_B3_integration_release_20261201_173608.log). 30 manifest entries, 0 failed.

## Native and hosted acceptance results

[Actual local matrix](tests/release-matrix/matrix.json) at source 594eaab runs E5-only, E6-only and both required suites through the CLI, discovering six E.5 and nine E.6 tests. Both genuine assertion mutations return nonzero, native failures retain attributable reports, and corrections generate fresh successful evidence. Actual disabled/missing native inventory, partial package/procedure scope, dependency edits, new/deleted paths, tampered JUnit, failed cleanup, unexplained database DDL and asynchronous relevant-input change all fail required acceptance. Scoped recovery checks remaining users zero. Earlier matrix5bf9079 and fourteen-test pilot versions remain historical evidence with explicit applicability, not the current source result.

[Hosted revalidation](tests/hosted-revalidation.json) verifies actual immutable run metadata, native reports, strict branch protection, complete inventories and native OIDC certificates. It revalidates existing real executions and is not another Oracle run. Actual PR/manual selective/bulk/native execution receipts are in the [ledger](tests/hosted-ledger.json). Original E5 run 46684919254 and E6 run 46684943096 fail assertions and Testing. Corrected E5 run 46696225812 and current-base E6 run 46699193765 pass API-specific feedback and mandatory combined bulk. Integration46693666349 and release46700946640 each test their own actual proposed merge. Manual E5/E6/bulk uses the same visible action. Actual contracts46696444785 proves five CLI/action equivalent decisions, including refusal of a cryptographically valid wrong-workflow publisher. [Complete actual matrix log](tests/cli-action-native-equivalence.log) retains commands/results.

[Native release reports](tests/native-release/fresh-apxTest/evidence.json) show six plus nine passing native cases after fresh installation, [upgrade](tests/native-release/upgrade-apxTest/evidence.json) and [repeat](tests/native-release/repeat-apxTest/evidence.json). SQLcl PROJECT 25.4.1.0/build25.4.1.022.0618 owns the actual exported/committed source, stage/verify/release/package/deploy operations. Full source/test validation occurs before initial stage. Both native archives contain production objects and no test/fault/private-connection entries. [Final preservation](tests/native-release/retained-after-final-tests.txt) verifies 20 complete rows per schema and the native upgrade column after all tests. These real migration checks are separate from PL/SQL unit results.

## What each layer proves

A1 checks CLI/action syntax and platform declarations. A2 invokes27 synthetic disposable-Git/report tests: deterministic selection, ignore/conflict rules, dirty/new/deleted/renamed dependencies, policy independence, inventory/report/freshness/source/cleanup/authentication refusals and CLI/action contracts. Synthetic checks do not prove Oracle behavior. A3 executes the real local CLI matrix and revalidates all actual hosted receipts, including current release/native qualification and five-cell native attestation parity. Full B1/B2/B3 retain all pre-existing manifest entries plus E.21. Counts of20/22/30 describe manifest entries, not unique user scenarios or a coverage percentage.

The manual was [rehearsed](tests/manual-rehearsal.log), and the developer then operated actual [live CLI actions](sprint_E.21_handover.md#preflight-rehearsal-and-live-demonstration), including local acceptance, incomplete refusal, README reuse/staleness, E5-only execution and enforced native attestation. [Gallery](screenshots/index.html) shows actual app/public workflow states, and its final fifteen-capture source passes isolated hosted Chromium navigation in run46711711516. Native window-capture gaps are stated. Screenshots do not replace functional checks. Browser authentication and original two-session concurrency remain distinct historical regression scopes, not claims derived from privileged APEX setup.

## Environment and preservation

Prepared local Oracle 23.26.3.0.0/APEX 24.2.0/E5_UT 3.2.3.4508 uses Node 26.4.0, random E21 users and application812103. Hosted Node 24.22.3 uses the same Oracle/APEX with pinned UT3 v3.1.14.4197-develop. Manifests record actual versions; approved policy qualifies those builds. Current SQLcl release/build is pinned and checked before native processing. Historical Git states retain their separately qualified SQLcl versions. No scratch directory is an environment/credential authority.

Full integration uses a separate E.12 regression database and the E.21 companion hosted repository, preserving retained UAT. run_gate.py retains newly generated historical outputs under E.21 and restores every pre-existing historical file byte-for-byte, with a restoration receipt. It does not rewrite previous sprint evidence. Failed original observations and canceled/diagnostic attempts remain attributable. No mandatory assertion failure is waived by the generic YOLO threshold.

## All invocation artifacts

All timestamped logs, including earlier diagnostics and superseded version checks, remain linked below. Selected current-source final logs above govern closure.

[test_run_A1_smoke_20261201_155328.log](test_run_A1_smoke_20261201_155328.log).

[test_run_A1_smoke_current_20261201_160108.log](test_run_A1_smoke_current_20261201_160108.log).

[test_run_A1_smoke_native_auth_20261201_170655.log](test_run_A1_smoke_native_auth_20261201_170655.log).

[test_run_A1_smoke_release_20261201_172937.log](test_run_A1_smoke_release_20261201_172937.log).

[test_run_A2_unit_20261201_155328.log](test_run_A2_unit_20261201_155328.log).

[test_run_A2_unit_final_candidates_20261201_161441.log](test_run_A2_unit_final_candidates_20261201_161441.log).

[test_run_A2_unit_native_auth_20261201_170715.log](test_run_A2_unit_native_auth_20261201_170715.log).

[test_run_A2_unit_release_20261201_172946.log](test_run_A2_unit_release_20261201_172946.log).

[test_run_A2_unit_runner_identity_20261201_161701.log](test_run_A2_unit_runner_identity_20261201_161701.log).

[test_run_A2_unit_updated_20261201_160007.log](test_run_A2_unit_updated_20261201_160007.log).

[test_run_A3_integration_20261201_161103.log](test_run_A3_integration_20261201_161103.log).

[test_run_A3_integration_release_20261201_173221.log](test_run_A3_integration_release_20261201_173221.log).

[test_run_A3_integration_runner_identity_20261201_161932.log](test_run_A3_integration_runner_identity_20261201_161932.log).

[test_run_B1_smoke_20261201_160306.log](test_run_B1_smoke_20261201_160306.log).

[test_run_B1_smoke_frozen_20261201_162703.log](test_run_B1_smoke_frozen_20261201_162703.log).

[test_run_B1_smoke_release_20261201_173425.log](test_run_B1_smoke_release_20261201_173425.log).

[test_run_B2_unit_20261201_160313.log](test_run_B2_unit_20261201_160313.log).

[test_run_B2_unit_frozen_20261201_162708.log](test_run_B2_unit_frozen_20261201_162708.log).

[test_run_B2_unit_release_20261201_173443.log](test_run_B2_unit_release_20261201_173443.log).

[test_run_B3_integration_20261201_160405.log](test_run_B3_integration_20261201_160405.log).

[test_run_B3_integration_release_20261201_173608.log](test_run_B3_integration_release_20261201_173608.log).

[test_run_initial_red.log](test_run_initial_red.log).

## Final regression preservation and actual release merge

Full B3 passed 30/30 on 2026-12-01, including the actual E.21 Oracle matrix and hosted evidence verification. The [restoration receipt](tests/regression-replay/B3_integration_release-20261201_173608/restoration-receipt.txt) records 6,895 pre-existing historical files, 219 generated/changed outputs retained under this sprint, and exact pre-run bytes restored. No historical failure record is silently replaced. Release PR4 subsequently merged normally at 18:02:17 UTC as e914c5a2be19b1de260d6de3a7414f2f6b459634. [Merge receipt](tests/pr4-merged.json) and [source mirror audit](tests/source-mirror.json) establish tree equality with tested assembled source 594eaab and exact bytes/modes of all 36 mirrored files. Documentation and slide changes after these gates do not change tested product behavior.
