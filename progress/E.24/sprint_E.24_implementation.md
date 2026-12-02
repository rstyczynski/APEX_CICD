# E.24 implementation record

## Current state

All three assigned outcomes are implemented and their required quality gates pass. Final handover/closure is recorded separately in the handover and PLAN. [Setup](sprint_E.24_setup.md) and [design](sprint_E.24_design.md) own authority/approach, [checklist](requirements-evidence.md) owns acceptance and [tests](sprint_E.24_tests.md) owns observations. Preparation checkpoint commit: 87f56e8.

## PBI-097

Private sprint repository rstyczynski/APEX_CICD_E.24 created and cloned into sprint-work/E.24. Native SQLcl 26.3.2.330.1443 init creates matching project release 26.3.2.0. Native configuration exposes apex.apexlang, initially false; native set enables it. Both complete and filtered native config display fail unattended. Debug evidence identifies java.lang.IllegalArgumentException: count is negative: -3 in ProjectUtils.printTable; COLUMNS/LINES and set linesize do not resolve it. Inspect native-generated metadata instead; this supports configuration discovery without replacing PROJECT operations. No production metadata upgrade is performed.

Downloaded APEX 26.2 and SQLcl 26.3.2 match publisher integrity values. The recorded SHA256 pins identify actual bytes. Native APEX installation runs only in new E24PDB, created from PDB$SEED; its unused administrative account is locked. No retained source/target or secrets changed. The single-invocation native_sqlcl.py adapter selects the exact build, compares actual release to project metadata before lifecycle operations, invokes native SQLcl once and retains redacted output; it neither schedules nor implements the lifecycle.

## PBI-098

Selected application baseline under evaluation: the real historical E.6 Secure Greeting Laboratory captured in E.22 platform/application.sql, plus existing E.5/E.6 production definitions and behavioral assertions. Selection is an implementation choice, not a narrower acceptance criterion. Its inventory, target identities, five assets and runtime behavior are independently observed. Actual native capture, mapped deployment, 23-file byte comparison, binary asset checks, add/edit/delete/rename/shared definition checks, clean repeat exports and real HTTP/browser behavior are now recorded in the test report. Native output refusal is guarded by the shared E.19-derived adapter.

## PBI-101

Verified E.22 implementation maps src/ as shared but executes production fixture SQL, with a prepared-native branch hard-pinned to older build 25.4.1.022.0618. CLI implements run/verify, not record/reuse execution. That initial broad dependency assessment is superseded by verified existing prepared-target ABI availability. PLAN still governs genuinely broader missing PBI-093–095 behavior. No alternate selection/evidence authority or unassigned PBI completion is introduced.

## Material decisions

Use one isolated PDB to investigate native APEXlang compatibility before any qualified-state upgrade. New tooling is an experiment with pinned inputs, not an accepted production toolchain. Preserve all initial native failures and report their limits. Reuse real historical application/test inputs with exact provenance rather than fabricate an APEXlang app or compiler result. No production-retention decision yet.

## Current executable source and evidence

[source-state.json](source-state.json) pins companion main, frozen native release and repository URL. Root checkpoint 75d1542 preserves local lifecycle/fidelity evidence and the six native-output contracts. The companion retains native-generated source/distribution and visible Actions steps; the root checkout retains progress. The captured Git mutation history is a bundle for reproduction, not a settings or credential store. Source/private target profiles stay outside scratch and checkout. Hosted attempt 2 passes on its named controller; the current guard/controller passes its fresh run. The same guard now rejects actual APX partial-export/import diagnostics locally and in Actions. Compiler validation remains separate from fifteen utPLSQL behavioral tests and actual browser checks.

Root smoke/unit checks and the narrow local output adapter consume the exact selected validation-source snapshot at progress/E.24/validation-source, bound by per-file SHA256 to companion a81d0d8. This makes root validation available from a fresh progress checkout; full native lifecycle commands still require the independent companion clone. The snapshot is a byte-identical copy with provenance, not a second implementation or evidence authority. The companion checkout is explicitly ignored by root Git, preventing accidental gitlink publication.

## Retry: PBI-101.1 independent contract coverage

The previous all-work-dependent conclusion was too broad. Implemented eight specified native-input contracts against the unchanged E.22 verifier, with five actual captured native input files and complete byte/module/policy hashes. Relevant dirty/committed mutations select both existing suites and make prior feedback stale; README-only permits existing local acceptance; every synthetic baseline is refused by authenticated enforcement. Temporary Git/reports are cleaned per case. No production verifier, selector, workflow, .dbtools, src or dist bytes change. Companion qualification tests are mirrored exactly for root execution, with provenance. The later narrow prepared-source qualification below supersedes that initial assumption and supplies real CLI/authenticated Oracle propagation.

## Existing prepared-source compatibility increment

The active E.22-derived public qualification companion is version 0.3.0. Its shared core selector, verifier, authenticity module, CLI and JavaScript action remain unchanged. The prepared adapter adds only the qualified SQLcl/APEX context tuple; definitions recognize the added test-only package; policy records the actual pinned tools, full native source dependencies and sixteen-case inventory. Native preparation is mandatory in this policy, preventing the older fixture-production path from silently taking over. Nine context/refusal contracts cover that boundary.

Actual local development first deploys the frozen native 0.1.0 artifact to E24CLIPDB, with a separate committed-source reference schema and native target capture. All 23 APEX files/assets match committed bytes. An annotation-layout defect initially omitted the new utPLSQL test; verification rejected the reduced inventory. The corrected d0914ee candidate executes six entry and ten greeting/page-process cases and the existing verifier accepts local feedback. See [retained development reports](tests/prepared-cli-development/verify.log). A deliberately added target column makes both suites refuse independent installed-definition mismatch before behavioral execution; the column is removed through native SQLcl after the challenge. This is a real Oracle drift challenge, not forged evidence.

The GitHub workflow in public companion controller a0299d6 exposes native stage, verify, release, package, deploy and capture individually, followed by the same CLI and authenticated reusable action. Independently configured controller/trust binds the workflow Git blob and GitHub OIDC origin. Genuine failed outcomes are signed for attribution before functional verification; they must remain rejected. PR 1 starts with a compiler-valid no-op APEX process. Actual hosted red/corrected runs 46954064248 and 46956295774 now establish real functional refusal and acceptance through the same authenticated PR action. Final quality gates pass; closure remains a separate recorded operation.

YOLO decisions: qualify the existing prepared ABI instead of introducing broader PBI-093–095 behavior; use an authorized nonsecret public companion because native attestations are unavailable on this user-owned private repository; preserve the primary repository visibility and original demonstration PDB. Native private-failure/public-success capability probes are retained. SQLcl PROJECT, GitHub Actions, Git and the existing verifier retain their native responsibilities.

## Verified delivered increment

The original product remains frozen at 071fe7c/native release 0.1.0, with actual lifecycle/fidelity/UI evidence. Public qualifier a0299d6 executes the existing shared 0.3.0 CLI/core/auth/action; corrected proposed merge 0b42212 and native generated commit f33e85b identify the fresh sixteen-test qualification and exact 44-member 0.2.0 artifact. This controlled PR is an executable evidence case, not a claimed ordinary merge or production rollout. All source/role distinctions are pinned in [source state](source-state.json).

Every required A/B gate passes, including actual signed failure/correction, real stale/reuse challenges, independent source/native target binding, complete artifact provenance, exact twenty-pair upgrade/repeat preservation and cleanup. Read-only check_repeat.cjs strengthens the existing retention assertion to compare every expected key and field. The [test record](sprint_E.24_tests.md) and [quality receipt](tests/quality-gates.json) own actual results. Broader replay/mixed staging remains E.25 work, and existing production tool metadata is unchanged.
