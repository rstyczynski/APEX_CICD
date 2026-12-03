# E.26 design and validation specification

> Current disposition — 2026-12-03: Sprint E.26 and PBI-104 are Done by explicit Product Owner acceptance of the answer “request not supported by Oracle”. See the [closure decision](sprint_E.26_closure.md). The record below preserves the earlier criterion, findings and then-current unresolved status. Native failures and unverified functional capabilities remain unchanged; no Oracle documentation proof or delivery pass is invented.

## PBI-104

Status: Accepted

Accepted under explicit YOLO execution authority; this accepts the investigation plan, not unproven native capability. [Setup](sprint_E.26_setup.md), [checklist](requirements-evidence.md), [backlog](../../BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) and [test profile](../../docs/test-profile.md) own context, requirements and execution policy respectively.

## Native feasibility experiment

Use the frozen E.25 Git bundle in the new sprint repository, with its independent classic and APEXlang branches and combined pre-overlap revision 7e2c40a8d1d5283c21b8ec91a165f503886fd583. Read SQLcl built-in help/configuration and current Oracle references first. Assert project release 26.3.2.0 and actual qualified build 26.3.2.330.1443 before each lifecycle command. No version upgrade is designed. Reverify each independent stage and the combined state in both native global modes, then native restage and reverify. Only documented native configuration changes are allowed; never edit generated install implementation.

Investigate native component export/import and configuration granularity as supported alternatives. Distinguish application source from supplemental readable output. A project-wide switch does not establish a per-stage setting. A documented custom-SQL extension does not authorize replacing native APEX staging/import, nor can partial-import development support establish production release semantics. If a valid path emerges, update the exact test specification before implementation and use an isolated owned database clone with private profiles outside the checkout; verify ownership, reset and cleanup before use.

## Testing strategy and P15 audit

Affected boundaries: native APEX representation parsing, generated controller validation, source/staged freshness, native release identity, source/target fidelity and retained application data. No product/shared verifier logic changes are planned. Test remains integration; Regression remains smoke/unit/integration. No new unit layer is required for unchanged native tools and evidence prose. History renderer is reused with sprint-label changes only and must receive syntax/link/escaping verification; it is not acceptance authority.

Focused feasibility checks run first (rough estimate 5–30 seconds/native command), before database cloning and remote pipelines. New integration IT-1 must prove R1–R6 on the actual candidate, not merely assert that native refusal occurred. IT-2 covers stale/conflict refusal and correction on that same successful path. Optional IT-3 verifies R7 only with an applicable authoritative documentation passage. Expected native refusal is diagnostic evidence and fails the success branch. No green receipt is issued for an absent criterion.

Existing regression selection: source/pin smoke, shared selection/evidence/version contract unit checks and native provenance/data-preservation integration from the existing apexlang domain. New tests must exclude reused assertions. Existing unchanged platform/runner/concurrency/research scenarios are excluded because this investigation changes neither their source nor interfaces. Full executable component membership will be finalized only after a supported delivery path determines actual changed dependencies; do not register an invented passing component while feasibility is unresolved. A3 must pass before B1/B2/B3; pending A3 leaves downstream qualification gates unexecuted, not waived. Independent documentation/archive checks can run during feasibility without claiming B qualification.

Immutable frozen branches may be reused with recorded object identities; prior logs are historical comparisons only. Any source/stage/configuration change reruns native verification; changed candidate/policy/tool/environment reruns its affected tests. No historical receipt validates the new candidate. No runtime savings are claimed without equal-workload measurement.

## Test specification

IT-1: native verification/package/deploy/repeat of independently staged mixed formats for app 812103 in one release; query source and target plus actual UI/behavior and retained data. Requires supported native feasibility and an owned isolated Oracle target. Pending.

IT-2: stale and overlapping inputs fail before accepted delivery; corrected same mixed candidate revalidates and preserves intentions. Requires IT-1 path, not two separate apps or a common-format stage. Pending.

IT-3: cite the exact Oracle restriction for this scenario/build, reproduce native boundary, explicitly report capability unavailable. No qualifying passage identified at design time. Pending.

Material decision: freeze deployment until verification succeeds. Packaging a failed composition or manually importing selected components would not establish PBI-104. If documented native technology cannot meet the criterion, follow P1.4 and report the mismatch and alternatives for a Product Owner decision; do not implement a substitute. This is a feasibility decision gate, not a routine approval pause.

## Continuation diagnostic refinement

With the exact criterion retained, independently refresh the preserved overlapping APX-source/staged-payload case and then return to the combined pre-overlap revision. Compare native error identities before/after, rather than calling rejection of every mixed candidate conflict protection. This diagnostic can establish present same-format hash checking and correction only. It cannot satisfy IT-2's successful corrected mixed revalidation, IT-1 deployment or the R7 documentation alternative. No production/shared logic, gate level or acceptance change is introduced.

## Second continuation: native generated-format alternative

The exact criterion remains unchanged. The installed Oracle-supplied configuration metadata identifies `stage.generatedFormat` with allowed values `liquibase,sql`. On a new isolated branch derived from the same immutable combined source, use only native config set, stage and verify to test SQL-format staging under both APEX modes. The native stage error explicitly directs regeneration of install.sql or the distribution for the selected format. This is native PROJECT processing, not a custom import or manually patched payload. Preserve original branches and all diagnostics. No database deployment is allowed until native verification and independent intention composition both succeed.

P15 impact: the changed variable is the native generated stage format. Reuse unchanged immutable source/binary pins, existing protected read-only profile and historical diagnostic controls. Run only the fresh affected native restage/verify before any costly target preparation. The existing full acceptance and ordered A3/B1/B2/B3 remain pending; do not treat an alternative-format refusal as a passing substitute. No shared/product/helper algorithm changes or new unit layer is introduced. If native verify succeeds, return to test design for the complete combined candidate/behavior/preservation and conflict proof before any delivery claim. This native feasibility refinement is accepted under the original YOLO authority.
