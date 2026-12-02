# Sprint E.25 design

Status: Accepted in explicitly authorized YOLO mode, 2026-12-02. [Setup](sprint_E.25_setup.md) and [checklist](requirements-evidence.md) own analysis/traceability. This is an Elaboration experiment, not production adoption.

## Design

### Sprint E.25

#### PBI-099 — Native mixed staging

A-01 classic developer changes the Hello-facing definition in a private native capture; the APEXlang developer changes a distinct World-facing definition from the same accepted application baseline. Preserve same logical identity and existing component ownership. Use independent native stage invocations/branches with one repository/session and inspect generated application changesets. Assemble through Git/native PROJECT only; do not rewrite generated lifecycle output to simulate composition. A native release/artifact may qualify only after both intentions survive deployment/repeat and fresh combined validation. If native PROJECT replaces one full application snapshot or cannot combine separate formats, retain exact source/stage/artifact/target evidence and alternatives; no custom replacement.

#### PBI-100 — Stale and conflicting contributions

Extend that same fixture with a stale snapshot and an overlapping page/shared definition. Inspect native verify and install semantics, record whether a later install erases the first contribution or source format wins, and never describe successful text merge as acceptance. A demonstrated inability to protect the mixed release takes the expressly permitted limitation branch. Corrected common-format integration is an alternative requiring Product Owner selection, not mixed-staging success.

#### PBI-102 — Representative replay

Use the existing synthetic E.5/E.6 greeting fixture and shared E.22-derived 0.3.0 verifier, exact SQLcl 26.3.2.330.1443/APEX 26.2 pins. Preserve E24 identifiers as fixture identities, not sprint lifecycle claims. A fresh task/PR changes a visible page definition or embedded process, is staged/verified/released/packaged/deployed by native PROJECT and tested through real utPLSQL/APEX UI. Independently validate source/capture/definitions/target identity. Exercise upgrade/repeat retained data and failure/refusal boundaries on an owned target. E.24 exact unchanged overlapping observations may be cited with their tested versions; each new assembled candidate needs fresh complete validation.

[Oracle PROJECT reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html) confirms native lifecycle command boundaries; exact mixed semantics remain experimental. The [GitHub workflow reference](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds) documents needs and always semantics. Retrieved 2026-12-02. Existing shared verifier's authenticated policy/controller/workflow bindings remain authoritative.

#### PBI-103 — Historical comparison

Compare each unique story to actual classic records, source/fixture identities and assertions; do not derive historical results from closure prose alone. Record correctness/churn/conflict/setup observations and timing/effort only when measured. Versions, host, workload and sample count differ; causal savings and production readiness remain unclaimed. Use replay and mixed evidence without another classic campaign.

## BUG-1 design

Retain raw reports before platform cleanup and authenticated reports before final publication. Add a visible native workflow step requiring needs.oracle.result == success immediately before green publication. Failed verifier/authentication or upstream execution/cleanup still reaches the existing red publication. Add a workflow_dispatch-only controlled failure after actual cleanup has removed private material/database, so a real passing report is retained while the upstream job is failed. Fresh dispatch with no injection must re-create native Oracle/app/test state and publish green for the same current PR. This injection is a fault experiment, not simulated Oracle behavior. No helper controls pipeline sequencing.

### Testing Strategy

Test: integration. No new pure product/support function is introduced by this workflow condition; hosted workflow tests and actionlint check the native orchestration change. If later support logic changes, specify meaningful new unit cases and reconcile PLAN before construction. Regression: smoke, unit, integration, scoped to the real replay/apexlang/shared verifier domain with explicit exact A/B partition to avoid repeating the same checks.

New IT-1: real hosted cleanup failure and fresh cleanup success, genuine passing Oracle reports retained, authenticated status failure/success linked to immutable PR/head/base/controller. About 10–20 minutes/run, fresh isolated runner database; two runs required by PLAN. Sources/trust/runner/policy changes repeat affected runs. IT-2: same-application mixed separate stage/source/target evidence and permitted limitation, including stale/conflict extension. About 1–5 minutes/native command on prepared isolated target. IT-3: real selected actor replay and fresh candidate attribution/behavior, upgrade/repeat and failure boundaries. Reuse IT-1 candidate and exact E.24 observations only where identical obligations are met. IT-4: historical comparison traceability and no invented metric/pass, screenshot/gallery/archive/handover checks.

Fast development: actionlint and source identity/trust review before costly hosted setup. Existing core/auth/CLI/action algorithms and definition/version/context/output guards remain shared. B1 validates exact local/snapshot/workflow/tool identity; B2 reruns active existing contracts; B3 inspects native artifact/capture/definition/repeat/cleanup provenance for the final candidate. Partition A/B assertions, retain full required union and timestamped logs. Historical full integration aggregates/controllers/platform research are excluded because they neither changed nor prove the new format; classic behavior references remain comparisons only. Existing E.24 candidate passes are not new-candidate authority.

P15 cost/coverage audit: private native attestation is unavailable on the already observed account; use the same supported public native GitHub attestation mechanism on only synthetic/already-public inputs. Exact pins/lockfile reuse immutable bytes; no mutable environment or cached acceptance authority reused. Each job owns cleanup; local schema/app ownership verified before writes. Measure actual costs from run records; no savings claim without equal workloads. New helper code, if needed, is limited to evidence inspection/one native command and receives its own meaningful checks.

## Test Specification

IT-1 maps B1/R102 to tests/integration/test_apexlang_replay.sh:test_replay_cleanup_status: inspect two downloaded genuine runs, native sixteen-case passing reports, successful cleanup vs injected failure, raw/auth artifacts and actual Testing statuses for the current PR identity. Missing receipts fail, never skip.

IT-2 maps R99/R100 to test_replay_mixed: require exact native stage logs, source and distribution identities and observed target outcome, including stale/overlap, or assert documented reproducible native limitation with coexistence unqualified. Missing experiment fails.

IT-3 maps R102 to test_replay_stories: require source-linked selected/omitted inventory and actual fresh replay/provenance/behavior/retention receipts, with E.24 reuse explicitly scoped. Missing story proof fails.

IT-4 maps R103/H1–4 to test_replay_handover: compare known/unknown measures and check actual local gallery/evidence/archive/presentation links and inspection receipts. File existence alone is insufficient.

B1/B2/B3 reuse concrete tests/smoke/test_apexlang.sh, tests/unit/test_apexlang.sh and tests/integration/test_apexlang.sh where scoped source identity remains applicable; final manifest selection will identify active E.25 receipts and preserve E.24 tests unchanged. New red skeletons registered in component_apexlang_replay.manifest. No duplicate test authority.

## Material decisions

YOLO: use same fixture/ABI and public attestation companion; retain source identity and disclose fixture scope. Single-app mixed composition remains experimental. Broader independent-operator/provisioning and all product UC coverage are not inferred from bounded replay. Native mismatch returns alternatives; no substitute implementation. No requirement weakened. Token statistics unavailable.

## Final executable scope refinement

The concrete apexlang_replay component now contains exactly seven shell functions: four new A3 integration consumers for cleanup/status, mixed limitation, real actor stories and handover; existing B1 source/pin smoke, B2 active contract regression and B3 native provenance/retention. New/existing manifests are disjoint and their union equals the component. PLAN declares that scope before final gates. Gate order is A3 then B1/B2/B3, with B exact subset selected through --new-only existing_tests.manifest. Existing active output/prepared/core/definition/version contracts protect shared dependencies; no new unit scope is added for test-only evidence readers. Fourteen earlier E.24 native-input algorithms remain unchanged and retain their exact-source applicability, while the E.25 real report receives a fresh relevant edit/stale refusal. No old receipt attests the new candidate.

## Ordinary integration and post-merge source qualification

After the required fresh clean run and independent authentic report recheck pass, ordinary main branch protection allows PR 1 merge without an administrative override. Preserve that actual merge record and require the merged tree to equal the tested proposed-merge tree. A new complete native bulk workflow dispatch validates the actual main merge revision and generates its own native archive; do not treat the PR source's older signed report as acceptance of the new merged candidate. Final B3/retention uses that actual integrated release and exact archive. PR fault/clean runs remain the separate BUG-1 pair and current-PR proof. No source, policy or trust control is changed to avoid this fresh check.
