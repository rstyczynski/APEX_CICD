# E.24 verification record

## Reporting correction — 2026-12-03

The passing E.24 gates and sixteen corrected Oracle cases below concern the APEXlang-only candidate, not independently staged Classic/APEXlang contributions combined into one release for the same app. E.25's subsequent combined verification failed, with no accepted mixed deployment or preservation proof for both changes. The [corrected E.25 report](../E.25/sprint_E.25_completion_report.md#reporting-correction--2026-12-03) and [PBI-104](../../BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) separate the unresolved capability from the completed experiment. Existing results are retained unchanged; no fresh Oracle run is claimed by this correction.

## Current execution state

All required gates pass in order: A2 unit (23 selected contract cases), A3 integration (two real-evidence groups), B1 smoke (two groups), B2 unit (43 existing active contracts) and B3 integration (native provenance, independent definitions and exact retained-data/repeat checks). The final B3 strengthens the earlier count/derived-value assertion with an actual complete expected row-set comparison. The [quality receipt](tests/quality-gates.json) identifies exact logs and hashes; [design](sprint_E.24_design.md) owns scope and [checklist](requirements-evidence.md) owns acceptance. The corrected hosted candidate passes all sixteen Oracle tests and authenticated PR Testing. The red candidate's one intentional behavioral failure authenticates but remains rejected. No synthetic contract result establishes Oracle execution or cryptography.

Earlier observations below preserve development failures and scope refinements chronologically. SQLcl/APEX qualification is isolated; retained APEX 24.2 and existing production metadata remain unchanged.

## Observations

Prepared database inventory reports APEX 24.2.0. Installed SQLcl clients report exact builds 25.4.1.022.0618 and 26.3.0.260.1620. Fresh SQLcl 26.3.2.330.1443 publisher MD5/SHA1 agree with the downloaded archive; its computed SHA256 is retained in toolchain-candidate.json. APEX 26.2 archive agrees with Oracle's published SHA256. These prove integrity/availability only, not qualification.

Native PROJECT init creates sqlcl.version 26.3.2.0 and apex.apexlang false by default. Native `project config set -name apex.apexlang -value true` reports success and changes that property to true. Thus the exact enabling property is observed rather than invented. `project config -list`, both whole and filtered, reports a table-rendering error in this unattended invocation. The helper treats that diagnostic as nonzero despite native process success. Inspecting generated metadata supplies the value; this is not yet a claim that export/stage work. Old 26.3.0 has no standalone apexlang help topic; its apex export supports APEXLANG. Use actual selected-build help rather than assume E.23's versioned reference applies verbatim.

## Artifacts

[Quality gates](tests/quality-gates.json), [current qualification identities](tests/qualification/manifest.json), [tool pins](toolchain-candidate.json), [source state](source-state.json), [gallery](screenshots/index.html) and [chat archive](chat/index.html) distinguish current acceptance from historical/development records. Exact execution logs follow. Earlier subset A2 logs are development increments, not the final ordered gates.

[test_run_A2_native_output_20261202T1825.log](test_run_A2_native_output_20261202T1825.log).

[test_run_A2_unit_20261202T195926Z.log](test_run_A2_unit_20261202T195926Z.log).

[test_run_A2_unit_subset_20261202T185612Z.log](test_run_A2_unit_subset_20261202T185612Z.log).

[test_run_A3_integration_20261202T200015Z.log](test_run_A3_integration_20261202T200015Z.log).

[test_run_B1_smoke_20261202T200114Z.log](test_run_B1_smoke_20261202T200114Z.log).

[test_run_B2_unit_20261202T200139Z.log](test_run_B2_unit_20261202T200139Z.log).

[test_run_B3_integration_20261202T200234Z.log](test_run_B3_integration_20261202T200234Z.log).

[test_run_B3_integration_20261202T201102Z.log](test_run_B3_integration_20261202T201102Z.log).

[tests/active-existing-development.log](tests/active-existing-development.log).

[tests/cli-apex-install.log](tests/cli-apex-install.log).

[tests/cli-capture-init.log](tests/cli-capture-init.log).

[tests/cli-capture-native.log](tests/cli-capture-native.log).

[tests/cli-definition-drift.log](tests/cli-definition-drift.log).

[tests/cli-definition-restore.log](tests/cli-definition-restore.log).

[tests/cli-deploy-native.log](tests/cli-deploy-native.log).

[tests/cli-feedback-2.log](tests/cli-feedback-2.log).

[tests/cli-framework-grants.log](tests/cli-framework-grants.log).

[tests/cli-green-capture-dirty-refusal.log](tests/cli-green-capture-dirty-refusal.log).

[tests/cli-green-capture-match.log](tests/cli-green-capture-match.log).

[tests/cli-green-capture.log](tests/cli-green-capture.log).

[tests/cli-green-deploy.log](tests/cli-green-deploy.log).

[tests/cli-green-exact-rows.log](tests/cli-green-exact-rows.log).

[tests/cli-green-repeat.log](tests/cli-green-repeat.log).

[tests/cli-green-retention-check-display-first.log](tests/cli-green-retention-check-display-first.log).

[tests/cli-green-retention-check.log](tests/cli-green-retention-check.log).

[tests/cli-package-native.log](tests/cli-package-native.log).

[tests/cli-pdb-create.log](tests/cli-pdb-create.log).

[tests/cli-preparation-2.log](tests/cli-preparation-2.log).

[tests/cli-release-mutation.log](tests/cli-release-mutation.log).

[tests/cli-retention-seed.log](tests/cli-retention-seed.log).

[tests/cli-source-reference.log](tests/cli-source-reference.log).

[tests/cli-stage-mutation-2.log](tests/cli-stage-mutation-2.log).

[tests/cli-stage-mutation.log](tests/cli-stage-mutation.log).

[tests/cli-users-prepare-failed1.log](tests/cli-users-prepare-failed1.log).

[tests/cli-users-prepare.log](tests/cli-users-prepare.log).

[tests/cli-utplsql-install.log](tests/cli-utplsql-install.log).

[tests/cli-verify-mutation-2.log](tests/cli-verify-mutation-2.log).

[tests/cli-verify-mutation.log](tests/cli-verify-mutation.log).

[tests/config-render-debug.log](tests/config-render-debug.log).

[tests/config-render-verbose.log](tests/config-render-verbose.log).

[tests/e24-active-verifier-development.log](tests/e24-active-verifier-development.log).

[tests/e24-cli-author-profile.log](tests/e24-cli-author-profile.log).

[tests/e24-cli-target-profile.log](tests/e24-cli-target-profile.log).

[tests/existing-prepared-interface-probe-reproduced.log](tests/existing-prepared-interface-probe-reproduced.log).

[tests/existing-prepared-interface-probe.log](tests/existing-prepared-interface-probe.log).

[tests/hosted-green/authenticated-evidence-46956295774/execution.log](tests/hosted-green/authenticated-evidence-46956295774/execution.log).

[tests/hosted-green/execution.log](tests/hosted-green/execution.log).

[tests/hosted-green/native-e24-46956295774/apex-install.log](tests/hosted-green/native-e24-46956295774/apex-install.log).

[tests/hosted-green/native-e24-46956295774/capture-init.log](tests/hosted-green/native-e24-46956295774/capture-init.log).

[tests/hosted-green/native-e24-46956295774/capture.log](tests/hosted-green/native-e24-46956295774/capture.log).

[tests/hosted-green/native-e24-46956295774/context-prepare.log](tests/hosted-green/native-e24-46956295774/context-prepare.log).

[tests/hosted-green/native-e24-46956295774/deploy.log](tests/hosted-green/native-e24-46956295774/deploy.log).

[tests/hosted-green/native-e24-46956295774/native-profile.log](tests/hosted-green/native-e24-46956295774/native-profile.log).

[tests/hosted-green/native-e24-46956295774/package.log](tests/hosted-green/native-e24-46956295774/package.log).

[tests/hosted-green/native-e24-46956295774/release.log](tests/hosted-green/native-e24-46956295774/release.log).

[tests/hosted-green/native-e24-46956295774/source-reference.log](tests/hosted-green/native-e24-46956295774/source-reference.log).

[tests/hosted-green/native-e24-46956295774/stage.log](tests/hosted-green/native-e24-46956295774/stage.log).

[tests/hosted-green/native-e24-46956295774/ut-install.log](tests/hosted-green/native-e24-46956295774/ut-install.log).

[tests/hosted-green/native-e24-46956295774/verify.log](tests/hosted-green/native-e24-46956295774/verify.log).

[tests/hosted-green/raw-evidence-46956295774/execution.log](tests/hosted-green/raw-evidence-46956295774/execution.log).

[tests/hosted-native-46937693953/e24-native-46937693953/apex-install.log](tests/hosted-native-46937693953/e24-native-46937693953/apex-install.log).

[tests/hosted-native-46937693953/e24-native-46937693953/fresh-deploy.log](tests/hosted-native-46937693953/e24-native-46937693953/fresh-deploy.log).

[tests/hosted-native-46937693953/e24-native-46937693953/native-profile.log](tests/hosted-native-46937693953/e24-native-46937693953/native-profile.log).

[tests/hosted-native-46937693953/e24-native-46937693953/native-tests.log](tests/hosted-native-46937693953/e24-native-46937693953/native-tests.log).

[tests/hosted-native-46937693953/e24-native-46937693953/package.log](tests/hosted-native-46937693953/e24-native-46937693953/package.log).

[tests/hosted-native-46937693953/e24-native-46937693953/project-verify.log](tests/hosted-native-46937693953/e24-native-46937693953/project-verify.log).

[tests/hosted-native-46937693953/e24-native-46937693953/repeat.log](tests/hosted-native-46937693953/e24-native-46937693953/repeat.log).

[tests/hosted-native-46937693953/e24-native-46937693953/seed.log](tests/hosted-native-46937693953/e24-native-46937693953/seed.log).

[tests/hosted-native-46937693953/e24-native-46937693953/target-prepare.log](tests/hosted-native-46937693953/e24-native-46937693953/target-prepare.log).

[tests/hosted-native-46937693953/e24-native-46937693953/test-cleanup.log](tests/hosted-native-46937693953/e24-native-46937693953/test-cleanup.log).

[tests/hosted-native-46937693953/e24-native-46937693953/test-context.log](tests/hosted-native-46937693953/e24-native-46937693953/test-context.log).

[tests/hosted-native-46937693953/e24-native-46937693953/ut-install.log](tests/hosted-native-46937693953/e24-native-46937693953/ut-install.log).

[tests/hosted-native-46941173445/e24-native-46941173445/apex-install.log](tests/hosted-native-46941173445/e24-native-46941173445/apex-install.log).

[tests/hosted-native-46941173445/e24-native-46941173445/fresh-deploy.log](tests/hosted-native-46941173445/e24-native-46941173445/fresh-deploy.log).

[tests/hosted-native-46941173445/e24-native-46941173445/native-profile.log](tests/hosted-native-46941173445/e24-native-46941173445/native-profile.log).

[tests/hosted-native-46941173445/e24-native-46941173445/native-tests.log](tests/hosted-native-46941173445/e24-native-46941173445/native-tests.log).

[tests/hosted-native-46941173445/e24-native-46941173445/package.log](tests/hosted-native-46941173445/e24-native-46941173445/package.log).

[tests/hosted-native-46941173445/e24-native-46941173445/project-verify.log](tests/hosted-native-46941173445/e24-native-46941173445/project-verify.log).

[tests/hosted-native-46941173445/e24-native-46941173445/repeat.log](tests/hosted-native-46941173445/e24-native-46941173445/repeat.log).

[tests/hosted-native-46941173445/e24-native-46941173445/seed.log](tests/hosted-native-46941173445/e24-native-46941173445/seed.log).

[tests/hosted-native-46941173445/e24-native-46941173445/target-prepare.log](tests/hosted-native-46941173445/e24-native-46941173445/target-prepare.log).

[tests/hosted-native-46941173445/e24-native-46941173445/test-cleanup.log](tests/hosted-native-46941173445/e24-native-46941173445/test-cleanup.log).

[tests/hosted-native-46941173445/e24-native-46941173445/test-context.log](tests/hosted-native-46941173445/e24-native-46941173445/test-context.log).

[tests/hosted-native-46941173445/e24-native-46941173445/ut-install.log](tests/hosted-native-46941173445/e24-native-46941173445/ut-install.log).

[tests/hosted-native-attempt1-failed.log](tests/hosted-native-attempt1-failed.log).

[tests/hosted-native-current.log](tests/hosted-native-current.log).

[tests/hosted-red/authenticated-evidence-46954064248/execution.log](tests/hosted-red/authenticated-evidence-46954064248/execution.log).

[tests/hosted-red/failure.log](tests/hosted-red/failure.log).

[tests/hosted-red/local-authenticated-recheck-escalated.log](tests/hosted-red/local-authenticated-recheck-escalated.log).

[tests/hosted-red/local-authenticated-recheck.log](tests/hosted-red/local-authenticated-recheck.log).

[tests/hosted-red/native-e24-46954064248/apex-install.log](tests/hosted-red/native-e24-46954064248/apex-install.log).

[tests/hosted-red/native-e24-46954064248/capture-init.log](tests/hosted-red/native-e24-46954064248/capture-init.log).

[tests/hosted-red/native-e24-46954064248/capture.log](tests/hosted-red/native-e24-46954064248/capture.log).

[tests/hosted-red/native-e24-46954064248/context-prepare.log](tests/hosted-red/native-e24-46954064248/context-prepare.log).

[tests/hosted-red/native-e24-46954064248/deploy.log](tests/hosted-red/native-e24-46954064248/deploy.log).

[tests/hosted-red/native-e24-46954064248/native-profile.log](tests/hosted-red/native-e24-46954064248/native-profile.log).

[tests/hosted-red/native-e24-46954064248/package.log](tests/hosted-red/native-e24-46954064248/package.log).

[tests/hosted-red/native-e24-46954064248/release.log](tests/hosted-red/native-e24-46954064248/release.log).

[tests/hosted-red/native-e24-46954064248/source-reference.log](tests/hosted-red/native-e24-46954064248/source-reference.log).

[tests/hosted-red/native-e24-46954064248/stage.log](tests/hosted-red/native-e24-46954064248/stage.log).

[tests/hosted-red/native-e24-46954064248/ut-install.log](tests/hosted-red/native-e24-46954064248/ut-install.log).

[tests/hosted-red/native-e24-46954064248/verify.log](tests/hosted-red/native-e24-46954064248/verify.log).

[tests/hosted-red/raw-evidence-46954064248/execution.log](tests/hosted-red/raw-evidence-46954064248/execution.log).

[tests/isolated-apex-health.log](tests/isolated-apex-health.log).

[tests/isolated-apex-install-retry1.log](tests/isolated-apex-install-retry1.log).

[tests/isolated-apex-install.log](tests/isolated-apex-install.log).

[tests/isolated-ords-install-retry1.log](tests/isolated-ords-install-retry1.log).

[tests/isolated-ords-install-retry2.log](tests/isolated-ords-install-retry2.log).

[tests/isolated-ords-install.log](tests/isolated-ords-install.log).

[tests/isolated-owner-prepare.log](tests/isolated-owner-prepare.log).

[tests/isolated-pdb-create.log](tests/isolated-pdb-create.log).

[tests/isolated-target-prepare.log](tests/isolated-target-prepare.log).

[tests/isolated-target-reset.log](tests/isolated-target-reset.log).

[tests/isolated-utplsql-install-retry1.log](tests/isolated-utplsql-install-retry1.log).

[tests/isolated-utplsql-install.log](tests/isolated-utplsql-install.log).

[tests/native-application-permissions.log](tests/native-application-permissions.log).

[tests/native-application-remove-api-resolved.log](tests/native-application-remove-api-resolved.log).

[tests/native-application-remove-api.log](tests/native-application-remove-api.log).

[tests/native-baseline-identities.log](tests/native-baseline-identities.log).

[tests/native-baseline-import.log](tests/native-baseline-import.log).

[tests/native-baseline-inventory.log](tests/native-baseline-inventory.log).

[tests/native-baseline-runtime-check.log](tests/native-baseline-runtime-check.log).

[tests/native-browser-database-check.log](tests/native-browser-database-check.log).

[tests/native-conflicting-target-state.log](tests/native-conflicting-target-state.log).

[tests/native-duplicate-definition-refusal.log](tests/native-duplicate-definition-refusal.log).

[tests/native-duplicate-page-refusal.log](tests/native-duplicate-page-refusal.log).

[tests/native-fidelity-add-edit-capture-retry1.log](tests/native-fidelity-add-edit-capture-retry1.log).

[tests/native-fidelity-add-edit-capture.log](tests/native-fidelity-add-edit-capture.log).

[tests/native-fidelity-add-edit-check.log](tests/native-fidelity-add-edit-check.log).

[tests/native-fidelity-add-edit-import.log](tests/native-fidelity-add-edit-import.log).

[tests/native-fidelity-add-edit-repeat-export.log](tests/native-fidelity-add-edit-repeat-export.log).

[tests/native-fidelity-delete-capture.log](tests/native-fidelity-delete-capture.log).

[tests/native-fidelity-delete-import.log](tests/native-fidelity-delete-import.log).

[tests/native-fidelity-rename-capture.log](tests/native-fidelity-rename-capture.log).

[tests/native-fidelity-rename-import.log](tests/native-fidelity-rename-import.log).

[tests/native-fidelity-restored-capture.log](tests/native-fidelity-restored-capture.log).

[tests/native-final-readonly-check.log](tests/native-final-readonly-check.log).

[tests/native-first-export.log](tests/native-first-export.log).

[tests/native-first-project-verify.log](tests/native-first-project-verify.log).

[tests/native-first-stage.log](tests/native-first-stage.log).

[tests/native-first-validate.log](tests/native-first-validate.log).

[tests/native-help-26.3.2.log](tests/native-help-26.3.2.log).

[tests/native-help-26.3.log](tests/native-help-26.3.log).

[tests/native-http-database-check.log](tests/native-http-database-check.log).

[tests/native-missing-theme-refusal.log](tests/native-missing-theme-refusal.log).

[tests/native-output-apexlang-green.log](tests/native-output-apexlang-green.log).

[tests/native-output-apexlang-red.log](tests/native-output-apexlang-red.log).

[tests/native-owned-author-app-removal.log](tests/native-owned-author-app-removal.log).

[tests/native-owner-profile.log](tests/native-owner-profile.log).

[tests/native-package-0.1.0.log](tests/native-package-0.1.0.log).

[tests/native-page-process-probe.log](tests/native-page-process-probe.log).

[tests/native-project-apexlang-config.log](tests/native-project-apexlang-config.log).

[tests/native-project-init.log](tests/native-project-init.log).

[tests/native-release-0.1.0.log](tests/native-release-0.1.0.log).

[tests/native-released-state-verify-connected.log](tests/native-released-state-verify-connected.log).

[tests/native-released-state-verify-offline.log](tests/native-released-state-verify-offline.log).

[tests/native-restore-frozen-application.log](tests/native-restore-frozen-application.log).

[tests/native-schema-substitution-config.log](tests/native-schema-substitution-config.log).

[tests/native-selection-contracts-first.log](tests/native-selection-contracts-first.log).

[tests/native-selection-skeleton-red.log](tests/native-selection-skeleton-red.log).

[tests/native-stage-simple-branch.log](tests/native-stage-simple-branch.log).

[tests/native-target-capture-init.log](tests/native-target-capture-init.log).

[tests/native-target-deploy-conflicting-app.log](tests/native-target-deploy-conflicting-app.log).

[tests/native-target-deploy-fresh.log](tests/native-target-deploy-fresh.log).

[tests/native-target-fifteen-tests-retry1.log](tests/native-target-fifteen-tests-retry1.log).

[tests/native-target-fifteen-tests.log](tests/native-target-fifteen-tests.log).

[tests/native-target-final-repeat-retention.log](tests/native-target-final-repeat-retention.log).

[tests/native-target-identities.log](tests/native-target-identities.log).

[tests/native-target-inventory.log](tests/native-target-inventory.log).

[tests/native-target-profile-reset.log](tests/native-target-profile-reset.log).

[tests/native-target-profile.log](tests/native-target-profile.log).

[tests/native-target-repeat-after-reseed.log](tests/native-target-repeat-after-reseed.log).

[tests/native-target-repeat-export.log](tests/native-target-repeat-export.log).

[tests/native-target-repeat-retention.log](tests/native-target-repeat-retention.log).

[tests/native-target-repeat.log](tests/native-target-repeat.log).

[tests/native-target-reseed-after-tests.log](tests/native-target-reseed-after-tests.log).

[tests/native-target-roundtrip-export.log](tests/native-target-roundtrip-export.log).

[tests/native-target-seed.log](tests/native-target-seed.log).

[tests/native-target-test-cleanup.log](tests/native-target-test-cleanup.log).

[tests/native-verify-simple-branch.log](tests/native-verify-simple-branch.log).

[tests/output-guard-regression.log](tests/output-guard-regression.log).

[tests/page-process-metadata.log](tests/page-process-metadata.log).

[tests/partial-apex-removal.log](tests/partial-apex-removal.log).

[tests/preparation-privilege-cleanup.log](tests/preparation-privilege-cleanup.log).

[tests/prepared-cli-development/attempt-1/execution.log](tests/prepared-cli-development/attempt-1/execution.log).

[tests/prepared-cli-development/attempt-2/execution.log](tests/prepared-cli-development/attempt-2/execution.log).

[tests/prepared-cli-development/definition-drift/execution.log](tests/prepared-cli-development/definition-drift/execution.log).

[tests/prepared-cli-development/verify.log](tests/prepared-cli-development/verify.log).

[tests/prepared-context-development.log](tests/prepared-context-development.log).

[tests/prepared-context-green.log](tests/prepared-context-green.log).

[tests/prepared-database-inventory.log](tests/prepared-database-inventory.log).

[tests/prepared-required-red.log](tests/prepared-required-red.log).

[tests/prepared-restart-health.log](tests/prepared-restart-health.log).

[tests/private-attestation-probe-failed.log](tests/private-attestation-probe-failed.log).

[tests/retry-manifest-preflight.log](tests/retry-manifest-preflight.log).

[tests/retry-native-source-smoke.log](tests/retry-native-source-smoke.log).

[tests/toolchain-mismatch-refusal.log](tests/toolchain-mismatch-refusal.log).

[tests/validation-snapshot-smoke.log](tests/validation-snapshot-smoke.log).

[tests/validation-snapshot-unit.log](tests/validation-snapshot-unit.log).

[tests/walkthrough-rehearsal.log](tests/walkthrough-rehearsal.log).

## Native preparation and baseline results

APEX retry install exits zero, registry APEX 26.2.0 VALID and zero invalid APEX objects. utPLSQL pinned at commit 072dfbc1d0ed37f8da9c0ff87823906483ea3887 installs with E24_DATA and reports v3.1.14.4197-develop. Temporary ORDS installer is dropped and framework account locked. Isolated ORDS 25.3.0.r2671248 serves port 8184. Earlier ORDS/utPLSQL prerequisite errors and repairs remain in the bug record. New credentials use ephemeral private native profiles and managed native ORDS wallet, never checkout scratch.

Native export captures one app, three package specs, three bodies, four tables and a foreign-key definition. .apx/MMD/native assets are actual output. Native apex validate succeeds. All five exported and staged icon byte hashes agree with database BLOB SHA256. Native stage/verify on e24-qualification reports Errors 0, Warnings 0, Info 17. Native release 0.1.0 is frozen at 071fe7c859a8f96d97536da76c8024222637ebe0, tag e24-native-0.1.0. All 43 ZIP member bytes match that Git state's dist paths. The artifact has staged .apx and target-time native import, not precompiled classic SQL. Archive provenance is retained in native-artifact-provenance.json.

The original slash-branch native verify is a FAIL (one error), despite process zero. A narrow branch-choice recovery yields native zero errors without editing generated changelogs. The first target deployment is a deliberate conflict FAIL: native APEX refuses application 812103 in another workspace, while Liquibase erroneously records EXECUTED and reports success. Output rejection prevents acceptance. Target-state observation and disposable reset are retained, never claimed as successful failed-release recovery. The author app is subsequently removed through documented APEX_APPLICATION_INSTALL in its own workspace, preserving its original business row; source and baseline evidence are frozen. Fresh target deployment is now underway.

Actual baseline Chrome sign-in, request input, success and duplicate refusal are captured in the gallery. Independent SQL assertions establish exactly one complete request/audit pair. Browser connector unavailable was resolved by native Chrome access. Terminal access remains unavailable by tool policy; logs preserve native CLI actions.

## Native mutation, restoration and real runtime observations

Add/edit import and native capture preserve the 1,045-byte binary asset with SHA256 a955720d90f770126e21020bec326beffd85d5b891941be41ff7858786d38b29, added page 10, page title edit and shared APP_NAME substitution. Initial capture refused dirty source; committing the authored input and retrying succeeds. Native canonical defaults are exposed in the retained diff. A repeat export is clean. Rename capture starts from the clean pre-rename source while Oracle already contains the renamed page: the old path is deleted and new path added. Full native ZIP import deleting page 10 and the binary file followed by capture removes both paths and their declaration. See native-fidelity-* logs/diffs and fidelity-capture-history.bundle, verified with git bundle verify. ZIP import changed a deployment-context field; no claim that every import form preserves checksumSalt is made.

Restoring the original native application with its frozen deployment context succeeds. Native re-export has a clean Git status and all 23 application files exactly match the frozen source, with no normalization (tests/native-restored-baseline.json). Independent SQL finds page 10 and fidelity-probe.bin absent. Tests/native-browser-database-check.log proves the mapped app/workspace/schema/alias, zero invalid production packages and all fields of twenty retained pairs still intact.

Actual authenticated HTTP form posts reach the reconstructed app, submit a successful PL greeting, reject the duplicate with ORA-20403 and reject DE with ORA-20402. The HTTP receipt retains no HTML, session or CSRF tokens. Native SQL separately proves exactly one Hello APEXlang round trip request/audit pair and zero denied rows. Native Chrome access later recovered; the same journey with distinct UI request key is visibly exercised and captured in screenshots 06–12. Native SQL proves exactly one Hello APEXlang reconstructed UI pair, no duplicate and zero denied rows. These prove actual runtime behavior; compiler validation is separately recorded and supplies no behavioral pass.

The offline gallery opens directly through file: in native Chrome. Next changes baseline capture 1 to 2; Previous returns to 1; thumbnail 9 selects reconstructed success; full-resolution opens 09-target-success.png. Actual AX states and returned screenshot verify navigation/rendering. All local links receive a separate structural check before handover. Direct Terminal UI access remains denied; CLI evidence is exact logs, without recreated terminal images.

## Hosted native attempt 2 and current-controller retry

Run 46937693953 at 48e1bab4d17cfbf75320a83ed61e1f4010ae4ecc passes on a fresh hosted Oracle/APEX installation: exact tools, native verify/package/deploy, fifteen actual native behavioral tests, test-object cleanup, twenty retained pairs and identical-archive repeat. Downloaded evidence is in tests/hosted-native-46937693953/. This fixes the retained attempt-1 released-state verification and absent fixture cleanup failures. The output guard/controller changed subsequently; run 46941173445 at a81d0d8d5f3555698871005a0448c06c42d8eb90 is required for that candidate and is currently pending. Neither run implements PBI-101's CLI/authenticated PR verifier acceptance.

## Focused shared-verifier regression

`node --test sprint-work/E.22/test/core.test.cjs sprint-work/E.22/test/definitions.test.cjs` passes 40/40 contracts in 56.3 seconds on the unchanged E.22 implementation. These synthetic verifier/definition contracts protect existing stale-input, trust, path/mode, native-definition and CLI/action consistency boundaries. Mocked-provider cases do not prove authenticated GitHub or new APEXlang behavior. Actual command/results are retained in the timestamped chat tool timeline; this is focused regression, not a full sprint gate.

## Current hosted source and artifact qualification

Run 46941173445 completes successfully at actual controller a81d0d8d5f3555698871005a0448c06c42d8eb90 on 2026-12-02T18:43:08Z. Downloaded exact artifacts in tests/hosted-native-46941173445/ contain fifteen real Oracle cases with zero failures/errors/disabled, successful native repeat, exact target identity, all fields of twenty retained pairs and explicit private-profile/database removal. All 43 ZIP files equal Git dist at the run head. Both successful runs' complete member/hash comparisons are in tests/hosted-artifact-provenance.json. The raw final run/job APIs report global completed/success but retain inconsistent pending/in_progress individual step fields; those original responses are preserved rather than rewritten. Downloaded stage logs, full run log and artifact receipts corroborate the executed stages; no uncompleted per-step API field is fabricated as success.

All six Bash blocks from the current walkthrough execute successfully in tests/walkthrough-rehearsal.log. Actual native Chrome gallery render/navigation and application actions are separately observed. All 1,044 then-current local navigation/asset/evidence links resolve; later archive refresh requires renewed link validation. All 33 slides are rendered and visually inspected at 1280 × 720, with four image slides enlarged/rechecked; deck-validation-4.json passes structural/layout/import checks. None of these checkpoint results supplies PBI-101's unimplemented acceptance.

## Retry native-format contract qualification

Native-selection skeleton fails as specified, then eight concrete cases pass in 18.4 seconds in tests/native-selection-contracts-first.log. These use actual captured native source bytes with an unchanged generic core and policy, in disposable local Git contexts. Synthetic JUnit/feedback tests local decision logic only; enforced verification rejects it. A committed captured page addition, page deletion/rename, embedded PL/SQL edit, APP_NAME shared-definition edit, binary byte edit and MMD metadata edit each select e5/e6 and reject prior feedback. README-only selects no suite and preserves permitted local verification. No actual source-driven Oracle execution/reuse/PR pass follows from these unit contracts. Existing actual native Oracle/browser evidence remains tied to unchanged frozen product/controller inputs.

## Retry artifacts

[Expected red skeleton](tests/native-selection-skeleton-red.log), [first eight-case execution](tests/native-selection-contracts-first.log), [registered new-unit subset](test_run_A2_unit_subset_20261202T185612Z.log), [source smoke](tests/retry-native-source-smoke.log), [complete registry preflight](tests/retry-manifest-preflight.log), [render comparison](tests/retry-render-comparison.json) and [final deck package/layout/import validation](tests/deck-validation-5.json) preserve the independent retry results. Registered runner: two entries, zero failures; individual contracts: 6 + 8. This is a bounded local unit subset, not a pass for the absent real-integration criterion or all sprint gates. Twenty-nine final slide renders are byte-identical to their inspected predecessors; changed/new slides 3, 10, 31, 32 and 34 are inspected at 1280 × 720, including the closing slide.

## Real prepared-source and authenticated failure qualification

Development d0914ee uses the existing 0.3.0 prepared-target adapter, a separate independent committed-source reference and native PROJECT deployment to E24CLIPDB. Initial annotation layout executed fifteen cases but omitted the approved page-process test, so verification refused the reduced inventory. The repaired layout executes sixteen cases with zero failures/errors/disabled and the same CLI verifier accepts local feedback. Real target-column drift makes both suites refuse independent installed-definition mismatch; native SQLcl removes the column. [Development reports](tests/prepared-cli-development/verify.log) and [drift output](tests/prepared-cli-development/definition-drift/execution.log) retain both outcomes. The fresh active existing core/definition/version development check passes 43 cases in 54.25 seconds; it remains separate from ordered final gates.

Public companion PR 1, proposed merge cbaa75ef1ee148198a9dbd4211ddcc270aaf3858 (base/controller a0299d6 and head e0c7508), changes the actual page process to compiler-valid `begin null; end;`. Hosted run 46954064248 successfully stages, verifies, releases, packages, deploys and captures that native source, then executes sixteen Oracle cases. Exactly the deployed page-process case fails, with no errors or disabled tests. Fixtures/sessions are removed and production definitions match the independent source baseline. Native GitHub OIDC signs the failed result. The unchanged reusable action authenticates it and rejects functional acceptance with `Native execution failed; e6: Failed, errored or disabled native tests`. The workflow and the PR Testing status both fail. [Actual verifier output](tests/hosted-red/failure.log), [run](tests/hosted-red/run.json), [PR status](tests/hosted-red/status.json), [signed result](tests/hosted-red/authenticated-evidence-46954064248/evidence.json) and native artifact/bundle are retained. The successful intermediate Oracle job is a publication mechanism for attributable failed reports, not a passed acceptance gate.

Correction b16a97b restores the actual business call with a harmless native null statement so the proposed candidate retains a relevant APX diff. Fresh hosted run 46956295774 is in progress. No corrected hosted pass, full quality-gate result or closure is claimed yet.

The local enforced signature recheck first failed to initialize Sigstore inside the restricted cache environment. Repeating the same native verifier with authorized normal cache/network access succeeds in authentication and retains exactly the expected functional refusal, with no authenticity error. [Initial diagnostic](tests/hosted-red/local-authenticated-recheck.log) and [resolved recheck](tests/hosted-red/local-authenticated-recheck-escalated.log) distinguish environment failure from functional rejection. No alternate signer or skipped authenticity check is used.

## Corrected-source qualification and native repeat

Fresh proposed merge 0b4221224d3a8dba3d35e7a2ad919339d5ae96bb (base/controller a0299d6, corrected head b16a97b) passes all sixteen native tests in run 46956295774. The unchanged authenticated reusable action accepts the native GitHub-signed complete report, the workflow succeeds and PR Testing is success. [Hosted log](tests/hosted-green/execution.log), [run](tests/hosted-green/run.json), [PR status](tests/hosted-green/status.json) and [signed evidence](tests/hosted-green/authenticated-evidence-46956295774/evidence.json) retain actual results.

Native generated commit f33e85b directly descends from the tested proposed merge. Exact archive SHA256 db7bb789c0508a7d3b00d81865032157643a56ace1c189ebc3af8b135e4aa35c deploys locally from 0.1.0 to 0.2.0 and preserves all fields of twenty retained pairs. Identical repeat applies zero changes, with 22 changesets previously run, and preserves those fields again. Actual Oracle DBMS_METADATA after repeat still equals the independently frozen committed-source baseline. All 23 local re-exported APX/MMD/assets equal the hosted/candidate file set. The first re-export correctly refused an uncommitted earlier capture; committing that owned historical capture, then exporting afresh, resolves it without changing native source or suppressing the guard. [Repeat](tests/cli-green-repeat.log), [identity/data](tests/cli-green-retention-check.log), [definition receipt](tests/qualification/local-definition.json), [capture receipt](tests/qualification/local-capture/apex-match.json) and [traceable receipt hashes](tests/qualification/retention.json) identify exactly what is proved.

A2 passes three shell groups containing 23 contract cases (including five inherited guard cases kept with their new boundary). A3 passes two real-integration groups: genuine native-authenticated red/corrected CLI/PR decisions and seven relevant mutation refusals plus one permitted README reuse. B1 passes both smoke groups, including exact controller/source/tool/workflow checks. B2/B3 follow in the required order; no historical aggregate or synthetic provider establishes real Oracle/cryptographic behavior.

## Final gate interpretation

All five required gates pass without waiver. A2 retains five inherited guard contracts with their new refusal test and excludes them from B2, which runs the distinct 43 existing active contracts. A3 uses actual native-attested Oracle reports and the same CLI/action authority; its seven relevant mutations refuse dirty and committed stale input, and README-only local reuse preserves original run/time/bytes. B3 separately verifies every native archive member, direct candidate/native-commit ancestry and unchanged source, complete target capture, independent source-definition baselines, native cleanup, and the exact expected twenty request/audit rows after the same hosted artifact is deployed and repeated locally. No unavailable behavior is called passing.

Final audit adds a complete full-outer-join Oracle row-set comparison in [check_repeat.cjs](check_repeat.cjs), covering every expected key and all request/audit fields, then repeats the affected B3 gate. The actual row set and DBMS_METADATA result are retained in [local-definition.json](tests/qualification/local-definition.json). Earlier count-based B3 remains historical. This strengthens the assigned preservation check and changes no product source, runner, policy, trust or hosted candidate.

The full documented walkthrough executes seven Bash blocks successfully, including read-only checks on the preserved original UI target and all real-evidence consumers. GUI/gallery observations remain the earlier actual same-day native Chrome/HTTP interactions over the unchanged original frozen product; the later CLI review performs no new UI interaction and invents no capture. Presentation package/layout/import and visual review are separately recorded.
