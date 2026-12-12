# E.31 test execution record

## Current outcome

Formal quality gates are pending independent construction review. No regression suite is run, by the explicit E.31 plan. Development checks currently pass the three focused unit groups. The first actual Oracle/APEX/ORDS installation passed; the second 24.1 candidate failed native installation and has been selectively removed. Replacement native 26.1/ORDS 26.1.1 qualification is in progress. No partial result is acceptance of PBI-136.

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

Expected final success is three unit groups and two integration groups passing, with the live sequence reporting actual native acceptance. These final commands remain pending until construction review closes. A working development helper invocation with `--phase` is explicitly a development step and not the full gate.

## Artifacts

- [Initial red skeleton execution](tests/design-red-skeleton.log).
- [Pre-existing native workload identities](tests/preexisting-native-inventory.log).
- [Retained workspace fingerprint before first call](tests/retained-workspace-before.log).
- [First native stack installation](tests/dev-first-install.log).
- [APEX 24.1 preservation attempt and native failure](tests/dev-preserve-install.log).
- [Compatibility failure assessment](tests/apex-24.1-compatibility-failure.md).
- [Failed beta selective cleanup](tests/dev-failed-beta-cleanup.log).
- [Replacement beta native attempt](tests/dev-beta-26.1-install.log).

Final timestamped A2/A3 gate logs, repeat results, current source identities and UI/publication inspection will be added when actually executed.
