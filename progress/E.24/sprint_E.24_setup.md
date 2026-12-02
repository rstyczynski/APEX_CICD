# Sprint E.24 setup

## Contract

Activated on 2026-12-02 under the Product Owner's explicit end-to-end YOLO request. The [plan](../../PLAN.md#sprint-e24---qualify-native-apexlang-processing-and-test-evidence) assigns PBI-097, PBI-098 and PBI-101. Test: unit, integration. Regression: smoke, unit, integration. No other sprint is active. The user's persistence instruction overrides the generic ten-minute cap and personal-edit activation gate. Roles run serially through the manager and all four phase adapters; no delegation is required. The local wrapper and preferences govern evidence, P8 audits and P9 demonstration. No submodule update is authorized.

GitHub Actions owns visible sequencing, SQLcl PROJECT owns source capture, stage, verification, release, packaging and deployment, Git owns history, and utPLSQL owns behavioral execution. Only narrow supporting checks/adapters are permitted. The sprint work repository is private rstyczynski/APEX_CICD_E.24, created after confirming it did not exist. Progress belongs here in APEX_CICD. Final origin publication is authorized. No new persistent credentials/settings may be stored in scratch. The prepared-host read-only credential accommodation remains bounded by AGENTS; existing records are preserved.

## Analysis

[PBI definitions](../../BACKLOG.md#pbi-097-qualify-apexlang-sources-in-the-existing-native-project-pipeline) own mandatory acceptance. [E.23 investigation](../../docs/apexlang-investigation.md) is historical research, not a runtime pass. [SRS](../../docs/srs.md) owns actor goals; [architecture](../../docs/architecture.md#native-technology-responsibilities) owns native boundaries. Developer A-01 captures and reviews one application; reviewer/packager A-02 tests committed source and creates native releases; operator A-03 reconstructs it with private mappings; laboratory user A-04 verifies behavior. GitHub A-05 supports authenticated candidate gates.

The initial checkout was clean and E.24 had no evidence directory. Prepared Oracle inventory confirms APEX 24.2.0; available SQLcl clients report exact builds 25.4.1.022.0618 and 26.3.0.260.1620. Oracle publishes newer APEX and SQLcl downloads. Availability, checksums and real compatibility must be established, not inferred. Isolate qualification from retained author/UAT and use exact per-state metadata/client versions.

E.22 source exists in sprint-work/E.22 and .local-apex/e22-repo. lib/core.cjs maps src/ as shared, but policy installs fixture SQL and lib/oracle.cjs executes that list; CLI offers run/verify and no record/reuse execution mode. Thus Proposed PBI-093–095 are not presumed delivered. A narrowly scoped Product Owner question asks whether to implement only necessary prerequisite behavior; independent native investigation continues. No completed item is claimed.

The supported native Codex app-server thread/read interface succeeded after sandbox initialization failed and the required escalated retry succeeded. Timestamped paired archive snapshots preserve both outcomes, actual conversation and separate tools. Coverage is explicit in the [chat index](chat/index.md); buffers, unavailable content and later messages are not reconstructed. No --continue restart has been observed. Phase-level token accounting is unavailable.

See the [checklist](requirements-evidence.md), [design](sprint_E.24_design.md) and [test record](sprint_E.24_tests.md).

## Continuation refinement

The [materialized analysis](sprint_E.24_analysis.md) and [inception summary](sprint_E.24_inception.md) preserve the actual setup analysis and later source findings in the canonical locations. The initial broad prerequisite assumption above is superseded by verified existing prepared-target ABI availability. Same-chat retry/interruption snapshots are retained in the chat index as observed; unavailable launcher details are not reconstructed. Current construction continues under the accepted narrow design, with no established external approval blocker.
