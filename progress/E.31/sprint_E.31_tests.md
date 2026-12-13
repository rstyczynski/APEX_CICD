# E.31 test execution record

## Current outcome

Corrected immutable candidate 039605493c3614f089c338c2602a81589952825f passes A2 3/3 groups and complete A3 2/2 groups. A3 took 1592.25 seconds and completed all five native phases and final fixture cleanup. Its ORDS runtime-account, listener-only rotation and wrong-runtime-cache recovery observations close the previously missing R8 coverage in engineering validation. [Current immutable identity](tests/qualification-03960549.json), [native exit receipt](tests/A3-03960549.json), [A2](test_run_A2_unit_20261212_230815.log), [A3](test_run_A3_integration_20261212_230956.log). Independent [quality round 2](sprint_E.31_quality_review-2.md) verifies both findings resolved and allows native quality exit; no browser/publication/closure result is inferred.

The earlier e4037de7 full A3 also passed for its exact source, and its omitted account prompted the correction. Its [separate identity](tests/qualification-e4037de7.json) and [exit receipt](tests/A3-e4037de7.json) remain historical evidence. The first formal A3 failure is preserved too. Regression:none is explicit PO direction. These are distinct attempts, not repeated claims applied to changed source.

## What the checks prove

UT-1 covers strict selection, version/image pin boundaries, actual wrapper routing and tools-only dispatch with synthetic downloads in an empty checkout. It is not a real clean-desktop installation. UT-2 covers private-path/schema/permission validation, atomic cache updates, secret redaction, fresh directories under umask 022 and process exclusion across distinct caches. UT-3 covers ownership/consumer planning, legacy recognition/refusal, native-identity recovery including changed-label replacements and interrupted bookkeeping. Those doubles do not prove actual Podman deletion.

The real development alpha run proves database 23.26.3.0.0, APEX 24.2.0 VALID with no invalid APEX objects, native ORDS 25.3.0.r2671248, private cached SYSTEM/APEX ADMIN/APEX REST/LAB_USER authentication and real HTTP/static-file access. A SQL sentinel and an unrelated persistent marker passed. The retained original workspace fingerprint was recorded before the first wrapper call. It does not prove the full cleanup/preservation sequence or final changed candidate.

The 24.1 native failure proves only that the attempted unpatched combination failed validation on this host. The adapter returned nonzero; no internal grant workaround was applied. The separate selective cleanup log verifies six failed-stack resources, including the data/config/static volumes and secret, were removed. Its replacement26.1 pair subsequently passed the complete03960549 native acceptance and actual browser sign-in, recorded below.

## Commands and expected outcomes

The focused runner reads the exact manifest before sourcing checks. Unit tests use isolated fixtures. Integration runs destructive operations only in e31lab, validates native state after each operation, and keeps private inputs out of argv and logs. See the [design](sprint_E.31_design.md) for scenario inputs and acceptance mapping.

```bash
cd "$(git rev-parse --show-toplevel)"
bash tests/run.sh --unit --new-only progress/E.31/new_tests.manifest
bash tests/run.sh --integration --new-only progress/E.31/new_tests.manifest
```

These commands completed successfully on 03960549: three unit groups and two integration groups passed, with the live sequence reporting actual native acceptance. Rerun affected gates after a functional source change. The candidate identity and timestamped A2/A3 paths are maintained in [qualification-candidate.json](tests/qualification-candidate.json). The preserved e4037de7 record passes A2/A3; the runtime-account correction is now qualified by the current 03960549 candidate and its fresh completed gates. Earlier gate results do not qualify the revised source. A working development helper invocation with `--phase` is explicitly a development step and not the full gate.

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

These native records do not themselves prove browser or publication behavior; later actual observations are linked below.

## Failed qualification and correction

[First formal A3](test_run_A3_integration_20261212_120802.log) failed 2/2 groups. It had already verified actual alpha 24.2 and preserved beta 26.1, separate connections/private accounts, retained SQL sentinels, foreign-name refusal, and unrelated-consumer refusal without deletion. SYSTEM is a common user: rotation now uses CDB$ROOT with CONTAINER=ALL. The native [rotation/recovery check](tests/dev-private-account-rotation.log) and [special-character recovery](tests/dev-private-special-password.log) passed. The [tightened safe-only diagnostic verifier](tests/dev-private-safe-diagnostics.log) also passed. The missing chat/export-method.md is fixed. The structural checker accepts a visible, evidenced capture gap rather than inventing a requirement that every run must produce a screenshot despite the PO’s explicit unavailable-capture accommodation.

Round [5](sprint_E.31_implementation_review-5.md) identified diagnostic leakage from naive string replacement, old cache-layout incompatibility, and a nonprovisioned LAB_USER default. Round [6](sprint_E.31_implementation_review-6.md) independently verified all fixes. Private output is classified against raw results and only safe markers/error codes are returned; exact query results remain private. Old four-field caches migrate under lock, sibling account defaults remain separately correctable, and direct initialization exposes no unprovisioned account. These focused checks supplement, rather than replace, the repeated full native acceptance sequence.

## Runtime-account quality correction

Pinned ORDS install help identifies --proxy-user as the ORDS_PUBLIC_USER password. The installer supplied it the initial ORDS value, but earlier cache/verification only covered listener and REST-public-user fields. The new ORDS_PUBLIC_USER_PASSWORD entry retains that runtime default independently; legacy four/five/six-field layouts migrate under lock with an explicit uncertainty warning after any prior listener rotation. Native inputs now name SYS/runtime/REST account fields explicitly while retaining old low-level fallbacks. The preservation fixture adds real listener-only rotation/cache correction, unchanged runtime authentication, wrong-runtime-cache refusal and recovery. Fresh A3 verifies those additions: PRIVATE_CACHED_ACCOUNT_OK ORDS_PUBLIC_USER, PRIVATE_LISTENER_ROTATION_PASS and PRIVATE_RUNTIME_CACHE_RECOVERY_PASS. All seven pre-existing container identities remain unchanged after qualification; this is separate from the narrower workspace-user fingerprint and sentinel checks.

## Current gate and retained-state artifacts

- [Corrected-candidate formal A2](test_run_A2_unit_20261212_230815.log).
- [Corrected-candidate complete formal A3](test_run_A3_integration_20261212_230956.log).
- [Immutable current qualification](tests/qualification-03960549.json) and [current exit receipt](tests/A3-03960549.json).
- [All seven pre-existing container identities retained](tests/retained-native-identities-after.json).
- [Actual native browser observations](tests/browser-interactions.html) and [first direct viewport](screenshots/alpha-administration-start.png).
- [Post-gate fresh handover target preparation](tests/handover-target-preparation.log), distinct from the completed cleanup test.

Native Chrome control recovered browser access in an isolated Incognito window. Both actual ADMIN sign-ins passed: alpha APEX 24.2.0 and beta APEX 26.1.0. Starting forms and authenticated outcomes were captured directly, inspected at 1264×720, and indexed chronologically. Gallery thumbnail/previous/next/full-resolution/evidence links and latest chat HTML/tool navigation were clicked successfully. The local prerequisites preview rendered with its warning and separate preservation/cache instructions. [Actual observation record](tests/browser-interactions.html). Earlier unavailable captures remain explicit historical gaps; later views are not backdated. Final live prerequisite publication is separate.

## Final documentation and publication checks

[Static documentation audit](tests/document-static-check.json) verifies Bash parsing, three exact source SQL listings, local references and five traceability links. [HTML safety](tests/html-safety-check.json), [private-data scan](tests/privacy-audit.json) and check_delivery.py verify the offline delivery/archives without claiming native behavior. Published prerequisites1.3.0 has a built Pages revision and byte-for-byte source equality in [publication receipt](tests/publication-verification.json); the actual browser footer/changelog/index clicks are in [browser observations](tests/browser-interactions.html#live-prerequisites). [Fresh published sparse acquisition](tests/published-sparse-acquisition.json) verifies source dependencies and pre-engine unsupported-version refusal; no protected default stack was reinitialized. All16 qualified native source/test hashes remain unchanged. Documentation-only fixes do not invalidate the completed real A3; affected structural, source, visual and publication checks were repeated.
