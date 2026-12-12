# E.31 test execution record

## Current outcome

A2 passed all 3 groups and the complete A3 at 20261212_133025 passed all 2 groups in 1371.34 seconds on immutable source e4037de7bda69e289300291a3f959e01fee013eb. All five real native phases completed, including final cleanup. [Preserved qualification identity](tests/qualification-e4037de7.json), [exit receipt](tests/A3-e4037de7.json). This is a completed pass for that source, not a pending run or final R8 acceptance.

Independent [Phase 4 review round 1](sprint_E.31_quality_review-1.md) found an omitted installer-provided runtime credential: ORDS_PUBLIC_USER. Construction re-entry adds its independent cache/verification path and checkpoint migration. Focused units pass on the correction. Its fresh formal gates are pending construction recheck; no previous pass qualifies changed source. Regression remains none by explicit PLAN direction. Browser/Pages/handover checks remain separate and pending.

## What the checks prove

UT-1 covers strict selection, version/image pin boundaries, actual wrapper routing and tools-only dispatch with synthetic downloads in an empty checkout. It is not a real clean-desktop installation. UT-2 covers private-path/schema/permission validation, atomic cache updates, secret redaction, fresh directories under umask 022 and process exclusion across distinct caches. UT-3 covers ownership/consumer planning, legacy recognition/refusal, native-identity recovery including changed-label replacements and interrupted bookkeeping. Those doubles do not prove actual Podman deletion.

The real development alpha run proves database 23.26.3.0.0, APEX 24.2.0 VALID with no invalid APEX objects, native ORDS 25.3.0.r2671248, private cached SYSTEM/APEX ADMIN/APEX REST/LAB_USER authentication and real HTTP/static-file access. A SQL sentinel and an unrelated persistent marker passed. The retained original workspace fingerprint was recorded before the first wrapper call. It does not prove the full cleanup/preservation sequence or final changed candidate.

The 24.1 native failure proves only that the attempted unpatched combination failed validation on this host. The adapter returned nonzero; no internal grant workaround was applied. The separate selective cleanup log verifies six failed-stack resources, including the data/config/static volumes and secret, were removed. The 26.1 candidate requires its own live acceptance.

## Commands and expected outcomes

The focused runner reads the exact manifest before sourcing checks. Unit tests use isolated fixtures. Integration runs destructive operations only in e31lab, validates native state after each operation, and keeps private inputs out of argv and logs. See the [design](sprint_E.31_design.md) for scenario inputs and acceptance mapping.

```bash
cd "$(git rev-parse --show-toplevel)"
bash tests/run.sh --unit --new-only progress/E.31/new_tests.manifest
bash tests/run.sh --integration --new-only progress/E.31/new_tests.manifest
```

Expected final success is three unit groups and two integration groups passing, with the live sequence reporting actual native acceptance. The candidate identity and timestamped A2/A3 paths are maintained in [qualification-candidate.json](tests/qualification-candidate.json). The preserved e4037de7 record passes A2/A3; the runtime-account correction requires a new candidate and new gates. Earlier gate results do not qualify the revised source. A working development helper invocation with `--phase` is explicitly a development step and not the full gate.

## Artifacts

- [Initial red skeleton execution](tests/design-red-skeleton.log).
- [Pre-existing native workload identities](tests/preexisting-native-inventory.log).
- [Retained workspace fingerprint before first call](tests/retained-workspace-before.log).
- [First native stack installation](tests/dev-first-install.log).
- [APEX 24.1 preservation attempt and native failure](tests/dev-preserve-install.log).
- [Compatibility failure assessment](tests/apex-24.1-compatibility-failure.md).
- [Failed beta selective cleanup](tests/dev-failed-beta-cleanup.log).
- [Replacement beta native attempt](tests/dev-beta-26.1-install.log).


- [A2 first candidate](test_run_A2_unit_20261212_120355.log).
- [A2 corrected private-account candidate](test_run_A2_unit_20261212_132945.log).
- [First formal A3 failure](test_run_A3_integration_20261212_120802.log).
- [Completed full A3 for e4037de7](test_run_A3_integration_20261212_133025.log).
- [Candidate hashes and current gate results](tests/qualification-candidate.json).
- [Native live alpha handover verification](tests/handover-live-alpha.log).
- [Contemporaneous preserved-data readback](tests/handover-live-preserved-readback.log).
- [Sparse checkout dependency and early-refusal check](tests/sparse-checkout.json).
- [21-slide package/layout/import validation](tests/presentation-validation.json) and [individual visual inspection](tests/slide-inspection.json).
- [Static HTML escaping and local-asset inspection](tests/html-safety-check.json).

Browser/publication inspection remains pending and is not inferred from these records.

## Failed qualification and correction

[First formal A3](test_run_A3_integration_20261212_120802.log) failed 2/2 groups. It had already verified actual alpha 24.2 and preserved beta 26.1, separate connections/private accounts, retained SQL sentinels, foreign-name refusal, and unrelated-consumer refusal without deletion. SYSTEM is a common user: rotation now uses CDB$ROOT with CONTAINER=ALL. The native [rotation/recovery check](tests/dev-private-account-rotation.log) and [special-character recovery](tests/dev-private-special-password.log) passed. The [tightened safe-only diagnostic verifier](tests/dev-private-safe-diagnostics.log) also passed. The missing chat/export-method.md is fixed. The structural checker accepts a visible, evidenced capture gap rather than inventing a requirement that every run must produce a screenshot despite the PO’s explicit unavailable-capture accommodation.

Round [5](sprint_E.31_implementation_review-5.md) identified diagnostic leakage from naive string replacement, old cache-layout incompatibility, and a nonprovisioned LAB_USER default. Round [6](sprint_E.31_implementation_review-6.md) independently verified all fixes. Private output is classified against raw results and only safe markers/error codes are returned; exact query results remain private. Old four-field caches migrate under lock, sibling account defaults remain separately correctable, and direct initialization exposes no unprovisioned account. These focused checks supplement, rather than replace, the repeated full native acceptance sequence.

## Runtime-account quality correction

Pinned ORDS install help identifies --proxy-user as the ORDS_PUBLIC_USER password. The installer supplied it the initial ORDS value, but earlier cache/verification only covered listener and REST-public-user fields. The new ORDS_PUBLIC_USER_PASSWORD entry retains that runtime default independently; legacy four/five/six-field layouts migrate under lock with an explicit uncertainty warning after any prior listener rotation. Native inputs now name SYS/runtime/REST account fields explicitly while retaining old low-level fallbacks. The preservation fixture adds real listener-only rotation/cache correction, unchanged runtime authentication, wrong-runtime-cache refusal and recovery. Qualification of those additions is pending; the old completed run is retained rather than represented as sufficient.
