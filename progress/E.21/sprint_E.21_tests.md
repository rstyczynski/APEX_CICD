# E.21 test execution

## Current verified outcomes

New-code A1/A2 pass after native GitHub-authentication changes. A2 contains27 synthetic unit cases; these prove selection/verifier contracts, not actual Oracle behavior. The [real local matrix](tests/regression-e21-matrix/matrix.json) at dedicated source5bf9079 executes six E.5 and nine E.6 tests and all documented source/tamper/partial/failure/cleanup/race cases. Earlier source6d66e09 fourteen-test results remain historical. The final current-source A3 and full B1/B2/B3 are pending the release-bound receipt; they are not replaced by the earlier full30/30 regression.

Actual integration/manual/recovery receipts are in the [hosted ledger](tests/hosted-ledger.json). The [live demonstration](sprint_E.21_handover.md#preflight-rehearsal-and-live-demonstration) and full SQL manual rehearsal separately execute current actual CLI behavior. Native authentication uses GitHub/Sigstore; local feedback is labeled separately. Actual workflow contracts run46696444785 has five passing cells for valid, stale, tampered, incomplete and unauthorized native-signed evidence. Original assertion failures for each API fail native tests and Testing, and corrections generate fresh successful evidence.

## What the real negative cases prove

The actual local matrix changes wrapper, called package, table/constraints, tests, fault support, runner, APEX setup and tool inputs, and adds/deletes scoped files: verification rejects relevant stale contents. Tampered XML fails digest verification. Native package/single runs cannot authorize the complete suite. Real API mutations fail assertions and corrections pass. Disabled tests and removed native package annotations cannot satisfy approved inventory. Controlled cleanup login failure produces cleanup=false and rejection, followed by scoped recovery with remaining users zero. Unexplained DDL produces databaseMatch=false. An asynchronous relevant source edit produces freshness=false. Synthetic unit cases additionally cover Git rename/staging/untracked/exclusion/policy variations and CLI/action contracts; they are not substituted for these real behaviors.

## Environment and regression preservation

Prepared local Oracle23.26.3.0.0/APEX24.2.0/E5_UT3.2.3.4508 uses isolated random users and application812103. Hosted Oracle/APEX/UT3 is freshly prepared by visible workflows, with actual versions in each manifest. SQLcl current25.4.1.0/build25.4.1.022.0618 is pinned and checked before native processing. Existing historical gates select their own qualified states. Full regression uses the E.21 companion repository for hosted historical replay and a separate E.12 database, preserving retained UAT. run_gate.py saves new historical-test outputs under E.21 and restores every pre-existing historical file byte-for-byte, with a restoration receipt. Source stability and private cleanup remain asserted by their native tests.

## Artifacts

Every timestamped invocation remains linked below, including failed diagnostic attempts. A log's actual Gate process exit and source applicability govern interpretation. Final selected gate results will be identified after the release receipt is verified.

[test_run_A1_smoke_20261201_155328.log](test_run_A1_smoke_20261201_155328.log): process result 0.

[test_run_A1_smoke_current_20261201_160108.log](test_run_A1_smoke_current_20261201_160108.log): process result 0.

[test_run_A1_smoke_native_auth_20261201_170655.log](test_run_A1_smoke_native_auth_20261201_170655.log): process result 0.

[test_run_A2_unit_20261201_155328.log](test_run_A2_unit_20261201_155328.log): process result 0.

[test_run_A2_unit_final_candidates_20261201_161441.log](test_run_A2_unit_final_candidates_20261201_161441.log): process result 0.

[test_run_A2_unit_native_auth_20261201_170715.log](test_run_A2_unit_native_auth_20261201_170715.log): process result 0.

[test_run_A2_unit_runner_identity_20261201_161701.log](test_run_A2_unit_runner_identity_20261201_161701.log): process result 0.

[test_run_A2_unit_updated_20261201_160007.log](test_run_A2_unit_updated_20261201_160007.log): process result 0.

[test_run_A3_integration_20261201_161103.log](test_run_A3_integration_20261201_161103.log): process result 0.

[test_run_A3_integration_runner_identity_20261201_161932.log](test_run_A3_integration_runner_identity_20261201_161932.log): process result 0.

[test_run_B1_smoke_20261201_160306.log](test_run_B1_smoke_20261201_160306.log): process result 0.

[test_run_B1_smoke_frozen_20261201_162703.log](test_run_B1_smoke_frozen_20261201_162703.log): process result 0.

[test_run_B2_unit_20261201_160313.log](test_run_B2_unit_20261201_160313.log): process result 0.

[test_run_B2_unit_frozen_20261201_162708.log](test_run_B2_unit_frozen_20261201_162708.log): process result 0.

[test_run_B3_integration_20261201_160405.log](test_run_B3_integration_20261201_160405.log): process result 0.

[test_run_initial_red.log](test_run_initial_red.log): process result see log.
