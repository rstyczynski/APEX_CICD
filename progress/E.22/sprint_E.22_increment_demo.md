# E.22 increment demonstration

The user will inspect justified validation coverage, observe early refusal, run apxTest with attributable identity, and compare equal-coverage validation costs. The real starting state is this checkout, an installed Node/Python/Bash toolchain and the prepared Oracle/APEX laboratory. This is a code-bearing Elaboration increment for [PBI-090](../../BACKLOG.md#pbi-090-record-the-apxtest-version-in-test-evidence) and [PBI-092](../../BACKLOG.md#pbi-092-shorten-sprint-validation-while-preserving-required-coverage). [Manual](user_manual.md) owns prerequisites/recovery, [design](sprint_E.22_design.md) explains mechanisms, and [tests](sprint_E.22_tests.md) identifies current runs and limits. [Presentation](sprint_E.22_increment_demo.pptx), [gallery](screenshots/index.html), [archive](chat/index.html) and [handover](sprint_E.22_handover.md) are the review entry points.

## 1. Inspect the audited scope

The read-only manifest helper validates every record before tests/run.sh can source shell code or prepare the legacy fixture. The existing component manifest contains affected current source/trust/runner/native checks. It intentionally excludes unchanged historical domain engines after the dependency audit. In a shell already anywhere inside this checkout, establish the root and inspect the authoritative selection.

```bash
cd "$(git rev-parse --show-toplevel)"
code progress/E.22/sprint_E.22_regression_audit.md
code progress/E.22/sprint_E.22_design.md
bash tests/run.sh --unit --new-only progress/E.22/new_tests.manifest --list
bash tests/run.sh --unit --component e22_validation --list
```

Expected: two new unit entries and four existing unit entries. Listing starts no database and passes no assertions. Compare their requirements/dependencies in the design. T1/T2/T5/T6. Slides4–7.

## 2. Refuse an invalid selection before work

This temporary manifest contains one valid entry followed by an invalid path. Whole-manifest validation must refuse before running the first entry. The temporary input is outside the checkout and contains no credentials.

```bash
E22_BAD_MANIFEST="$(mktemp)"
printf '%s\n' 'unit:test_apxtest.sh:test_apxtest_version_contract' 'unit:../../bad.sh:test_bad' > "$E22_BAD_MANIFEST"
bash tests/run.sh --unit --new-only "$E22_BAD_MANIFEST"
```

Expected exit2 with Invalid manifest entry, no RUN line and no test/fixture startup. Correct the input using the valid component manifest and --list from stage1. Source/trust tests additionally exercise a hidden assume-unchanged edit and candidate self-approval: [record](tests/early-boundaries.json) shows nonzero rejection before the administrator command or output creation. These are actual CLI boundary tests; they do not prove hosted signature issuance. T3. Slides 9–10.

## 3. Prepare the current tool and inspect identity

The dedicated sprint repository holds actual immutable tool revisions. Git retrieves source, and npm ci installs exact locked dependencies without lifecycle scripts. This creates a disposable clone, not a new credential/configuration store. Use the same named shell session as stage1.

```bash
E22_WORK="$(mktemp -d)"
git clone --quiet https://github.com/rstyczynski/APEX_CICD_E.22.git "$E22_WORK/candidate"
git -C "$E22_WORK/candidate" checkout --quiet b9aa266eb008a998a0cbf04a901552136d969368
(cd "$E22_WORK/candidate" && npm ci --ignore-scripts --cache "${TMPDIR:-/tmp}/e22-npm-cache")
node "$E22_WORK/candidate/bin/apxTest.cjs" --version
```

Expected 0.2.1. The candidate's own metadata and caller environment do not supply the executing version. Version verification also checks package-lock agreement and the recorded package digest. V1. Slides 11–12.

## 4. Execute and inspect native evidence

apxTest directly installs the committed E.5/E.6 fixture SQL into random disposable users, gives them only fixture privileges, discovers annotated native utPLSQL tests and invokes ut.run. E.5 covers trim/invalid input/preservation. E.6 covers context/authorization, paired writes, duplicate handling, injected second-write failure and caller rollback. This helper executes test fixtures; it does not replace SQLcl PROJECT delivery. Complete SQL fixtures are visible in the dedicated source and inherited [E.21 SQL walkthrough](../E.21/sprint_E.21_increment_demo.md); this stage invokes the JavaScript tool, not a hidden deployment SQL file.

The OS-authenticated administrator command creates/removes these disposable users and APEX workspace mappings. No password is passed in the command. Do not change the prepared-host connection to another environment.

```bash
export APXTEST_ROOT="$E22_WORK/candidate"
export APXTEST_POLICY_COMMIT=b9aa266eb008a998a0cbf04a901552136d969368
export APXTEST_ADMIN_COMMAND='["podman","--connection","apex-cicd","exec","-i","--user","oracle","apex-db","bash","-lc","sqlplus -s / as sysdba"]'
node "$E22_WORK/candidate/bin/apxTest.cjs" run --all --out "$E22_WORK/native"
node "$E22_WORK/candidate/bin/apxTest.cjs" verify --evidence "$E22_WORK/native/evidence.json"
node -e 'const e=require(process.argv[1]); console.log("Executing apxTest",e.tools.apxTest,"package",e.apxTest.manifestSha256); for(const [s,r] of Object.entries(e.results))console.log(s,r.counts); console.log("source stable",e.freshness,"database match",e.databaseMatch,"cleanup",e.cleanup)' "$E22_WORK/native/evidence.json"
```

Expected six E.5 and nine E.6 tests, zero failures/errors/disabled, source/database/cleanup true, version 0.2.1 and ACCEPT: local developer feedback. Inspect both native JUnit files with code rather than treating a path as a result. V1/T5. Slides 13–14.

## 5. Compare real pre-upgrade and upgraded evidence

The integration exercise extracts tool revisions7413054 and b9aa266 from Git into separate temporary directories and executes each against the same committed candidate. Each runs fifteen actual native assertions, verifies with its own code and checks cleanup and unchanged retained bytes. The APXTEST_VERSION spoof value99.0.0 must not appear as executing identity. It creates a new timestamped retained evidence folder on each invocation.

```bash
node tests/version_upgrade.cjs
code progress/E.22/tests/upgrade-latest.txt
```

Expected PASS two real apxTest versions,30 native assertions. Follow the printed receipt and inspect each evidence.json:0.2.0 and0.2.1 have different manifest hashes, the same committed candidate and unchanged original report bytes. A new verifier may reject old runner freshness; distinguishable history does not authorize stale acceptance. V2. Slide 15.

## 6. Measure equal-coverage validation and qualify

The benchmark runs the same actual Node contracts three times in paired order. Baseline runs the whole relevant 43-case contract set twice; the partition runs the three new version cases and forty existing cases once each. It compares unique test IDs and checks source stability. It records wall time, top-level Node invocations and actual case counts. Both paths invoke the Node test runner twice at the top level: the saving comes from removing duplicate assertion/fixture work. It claims no database or hosted setup speedup.

```bash
python3 tests/validation_benchmark.py
code progress/E.22/tests/benchmark-latest.txt
```

Expected a passing identical 43-case union and measured medians. Repeating this experiment consumes several minutes and produces a new record. The final gate sequence uses the normal runner: new unit, new integration, existing scoped smoke, unit and integration. The [test record](sprint_E.22_tests.md) retains commands/logs and the separately required fresh hosted native qualification. T4/T5. Slides 16–19.

## 7. Inspect native qualification and retained limits

GitHub Actions visibly owns export/stage/verify/release/package/deploy. The actual E.22 native workflow verifies the qualified SQLcl release/build, a complete15-test inventory after fresh/upgrade/repeat, independent DDL challenges, retained rows and cleanup. Read its named job steps and downloaded receipts. This does not claim a new protected PR merge, production rollout or Lifecycle Architecture acceptance.

```bash
gh run view 46767609854 --repo rstyczynski/APEX_CICD_E.22
gh run view 46767609854 --repo rstyczynski/APEX_CICD_E.22 --log
code progress/E.22/screenshots/index.html
code progress/E.22/chat/index.html
```

Slides 20–23 explain verification, issues/recovery, completed/unfinished items and next decisions. The final slide invites questions. The handover records actual live steps and the YOLO decision without inventing a Product Owner reaction.

## Current presentation map

1. Traceable, shorter sprint validation.
2. Agenda.
3–7. Goal, acceptance, native ownership, audit and selected scope.
8–10. User journey, manifest refusal and source/policy boundaries.
11–15. Acquire/bind the tool, run native tests, inspect original reports and compare actual versions.
16–19. Measurement section, editable median chart, preserved coverage/setup counts and native qualification.
20–23. Actual hosted success, failures/recovery, delivered PBIs/children and next decisions.
24. Questions and next priorities.

The deck borrows the dark background and Arial/Courier role assignments from the project's [E.21 handover reference](../E.21/sprint_E.21_increment_demo.pptx). It uses current E.22 facts and captures. The native editable chart embeds the measured medians rounded to three decimal places and a source note. Raw measurements retain their original precision.

## Final gallery review and closure

Open the [offline gallery](screenshots/index.html), choose a thumbnail, use Previous/Next and open Full resolution or the associated evidence record. Reload the local file after regenerating it. [Actual final verification](tests/gallery-verification.md) records the16-capture page and all32 navigation destinations, including a visibly repaired sticky-header overlap. Slide22 now reflects Done for both parents and all four sprint children. [Handover](sprint_E.22_handover.md) and [closure](sprint_E.22_closure.md) own delegated YOLO acceptance and lifecycle limits.
