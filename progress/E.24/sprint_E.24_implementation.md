# E.24 implementation record

## Current state

Native lifecycle and fidelity observations are implemented and recorded; full sprint acceptance remains pending PBI-101 and final gates. [Setup](sprint_E.24_setup.md) and [design](sprint_E.24_design.md) own authority/approach, [checklist](requirements-evidence.md) owns acceptance and [tests](sprint_E.24_tests.md) owns observations. Preparation checkpoint commit: 87f56e8.

## PBI-097

Private sprint repository rstyczynski/APEX_CICD_E.24 created and cloned into sprint-work/E.24. Native SQLcl 26.3.2.330.1443 init creates matching project release 26.3.2.0. Native configuration exposes apex.apexlang, initially false; native set enables it. Both complete and filtered native config display fail unattended. Debug evidence identifies java.lang.IllegalArgumentException: count is negative: -3 in ProjectUtils.printTable; COLUMNS/LINES and set linesize do not resolve it. Inspect native-generated metadata instead; this supports configuration discovery without replacing PROJECT operations. No production metadata upgrade is performed.

Downloaded APEX 26.2 and SQLcl 26.3.2 match publisher integrity values. The recorded SHA256 pins identify actual bytes. Native APEX installation runs only in new E24PDB, created from PDB$SEED; its unused administrative account is locked. No retained source/target or secrets changed. The single-invocation native_sqlcl.py adapter selects the exact build, compares actual release to project metadata before lifecycle operations, invokes native SQLcl once and retains redacted output; it neither schedules nor implements the lifecycle.

## PBI-098

Selected application baseline under evaluation: the real historical E.6 Secure Greeting Laboratory captured in E.22 platform/application.sql, plus existing E.5/E.6 production definitions and behavioral assertions. Selection is an implementation choice, not a narrower acceptance criterion. Its inventory, target identities, five assets and runtime behavior are independently observed. Actual native capture, mapped deployment, 23-file byte comparison, binary asset checks, add/edit/delete/rename/shared definition checks, clean repeat exports and real HTTP/browser behavior are now recorded in the test report. Native output refusal is guarded by the shared E.19-derived adapter.

## PBI-101

Verified E.22 implementation maps src/ as shared but executes production fixture SQL, with a prepared-native branch hard-pinned to older build 25.4.1.022.0618. CLI implements run/verify, not record/reuse execution. Broader missing PBI-093–095 prerequisite disposition is pending as PLAN requires. No alternate selection/evidence authority or unassigned PBI completion is introduced.

## Material decisions

Use one isolated PDB to investigate native APEXlang compatibility before any qualified-state upgrade. New tooling is an experiment with pinned inputs, not an accepted production toolchain. Preserve all initial native failures and report their limits. Reuse real historical application/test inputs with exact provenance rather than fabricate an APEXlang app or compiler result. No production-retention decision yet.

## Current executable source and evidence

[source-state.json](source-state.json) pins companion main, frozen native release and repository URL. Root checkpoint 75d1542 preserves local lifecycle/fidelity evidence and the six native-output contracts. The companion retains native-generated source/distribution and visible Actions steps; the root checkout retains progress. The captured Git mutation history is a bundle for reproduction, not a settings or credential store. Source/private target profiles stay outside scratch and checkout. Hosted attempt 2 passes on its named controller; the current guard/controller passes its fresh run. The same guard now rejects actual APX partial-export/import diagnostics locally and in Actions. Compiler validation remains separate from fifteen utPLSQL behavioral tests and actual browser checks.

Root smoke/unit checks and the narrow local output adapter consume the exact selected validation-source snapshot at progress/E.24/validation-source, bound by per-file SHA256 to companion a81d0d8. This makes root validation available from a fresh progress checkout; full native lifecycle commands still require the independent companion clone. The snapshot is a byte-identical copy with provenance, not a second implementation or evidence authority. The companion checkout is explicitly ignored by root Git, preventing accidental gitlink publication.

## Retry: PBI-101.1 independent contract coverage

The previous all-work-dependent conclusion was too broad. Implemented eight specified native-input contracts against the unchanged E.22 verifier, with five actual captured native input files and complete byte/module/policy hashes. Relevant dirty/committed mutations select both existing suites and make prior feedback stale; README-only permits existing local acceptance; every synthetic baseline is refused by authenticated enforcement. Temporary Git/reports are cleaned per case. No production verifier, selector, workflow, .dbtools, src or dist bytes change. Companion qualification tests are mirrored exactly for root execution, with provenance. PBI-101.2 real CLI/authenticated Oracle propagation still depends on the explicit missing execution-adapter disposition.
