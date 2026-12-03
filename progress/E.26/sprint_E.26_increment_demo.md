# E.26 diagnostic demonstration and slide walkthrough

## Goal and starting state

This review explains the tested failure of same-application mixed native delivery and lets an engineer inspect/reproduce it. It does not demonstrate a completed PBI-104. The actual independent Classic and APEXlang branches originate in the E.25 synthetic app 812103. Fresh E.26 native checks use release 26.3.2.0/build 26.3.2.330.1443. The [18-slide presentation](sprint_E.26_increment_demo.pptx) borrows the dark palette, Arial body and Courier commands from the E.25 technical review, using current E.26 facts. The cover is intentionally plain for this technical investigation.

[Requirements](requirements-evidence.md) own coverage, [results](sprint_E.26_tests.md) own execution, [source review](oracle-sources.md) owns source interpretation and [handover](sprint_E.26_handover.md) owns review state. [Manual](user_manual.md), [gallery](screenshots/index.html) and [chat archive](chat/index.md) provide operating context and accessible history. The gallery opens locally without a server or external assets.

## 1. Understand the promised journey — slides 1–5

The Classic developer changes the Hello page title to `E25 Hello classic contribution`. The APEXlang developer renames the separate World list definition to `WORLD_ENTRIES.E25_WORLD`. Both start from the same application baseline, stage independently and verify. The required next journey is integration into one native release, successful verify/package/deploy/repeat and independent source/target, behavior and existing-data preservation checks. R1–R6 require that complete mixed path. The current native failure stops before release and target mutation.

Git owns branch history. SQLcl PROJECT owns lifecycle operations. The APEXlang compiler checks structural definitions. Oracle queries and actual application interactions would prove final behavior/data. The existing invocation helper supplies only release/build prechecks, a native process invocation and output capture/diagnostic checking. It does not implement a pipeline or decide acceptance.

## 2. Inspect exact source and pins — slides 6–7

### Command explanation

The following read-only Git operations show the two preserved stages and combined metadata. The `code` command opens the current source-state and native logs in VS Code; it must be available on PATH. The existing prepared checkout is `sprint-work/E.26`. On another checkout, first clone the private sprint repository to that directory using authorized GitHub access. Native reproduction additionally requires the prepared host prerequisites in the manual; no secret setup is hidden here.

```bash
cd "$(git rev-parse --show-toplevel)"
git -C sprint-work/E.26 log -1 e26-classic
git -C sprint-work/E.26 log -1 e26-apexlang
git -C sprint-work/E.26 show e26-combined:.dbtools/project.config.json
code progress/E.26/source-state.json
```

Expected: b714a54 and cb2575f, project e25mixed, SQLcl version 26.3.2.0. [Source state](source-state.json) gives full identities. [Archive pin check](tests/tool-pin-verification.json) establishes that the current SQLcl download matches the exact recorded SHA256. The helper also checks actual executable release/build before lifecycle commands. No tool version or project version was edited.

## 3. Reproduce the independent passes — slide 8

### SQL and invocation explanation

The complete SQL below performs native verification only. It uses saved protected profile e25-target outside the checkout, authenticating the reused E25PDB fixture. The existing helper selects the recorded SQLcl/JDK, checks release/build against project metadata, invokes native verify and records stdout plus diagnostics. It does not deploy or mutate target data. Its internal process exits return a shell status; no command below exits the reader's interactive shell. Each Git switch selects an existing immutable stage.

```sql
project verify -verbose
```

The identical SQL is [verify-verbose.sql](tests/verify-verbose.sql). Both commands were freshly executed, including the later walkthrough rehearsal.

```bash
git -C sprint-work/E.26 switch e26-classic
python3 progress/E.25/native_sqlcl.py progress/E.26/tests/verify-verbose.sql progress/E.26/tests/rehearsal-classic.log --cwd sprint-work/E.26 --connection e25-target
git -C sprint-work/E.26 switch e26-apexlang
python3 progress/E.25/native_sqlcl.py progress/E.26/tests/verify-verbose.sql progress/E.26/tests/rehearsal-apexlang.log --cwd sprint-work/E.26 --connection e25-target
```

Expected: native `Errors: 0` for each, helper returns zero. This proves independent stage validity, not R1 combined release. Bundle cloning initially lacked local main: creating `main` at the frozen baseline repaired the setup error before these passes. The E.26 published repository includes main directly.

## 4. Inspect the combined APEXlang refusal — slide 9

### SQL and invocation explanation

Use the same full `project verify -verbose` SQL and helper from stage 3, selecting the combined pre-overlap branch. No source or generated controller is edited. This is the actual combined candidate whose independent stage payloads must both be retained.

```sql
project verify -verbose
```

```bash
git -C sprint-work/E.26 switch e26-combined
python3 progress/E.25/native_sqlcl.py progress/E.26/tests/verify-verbose.sql progress/E.26/tests/rehearsal-combined.log --cwd sprint-work/E.26 --connection e25-target
code progress/E.26/tests/rehearsal-combined.log
```

Expected: helper returns nonzero. Native `Errors: 1`, `ApexChangelogFilesValid`, missing `f812103/`. Native APEXlang source/stage payload matching otherwise passes. The [actual capture](screenshots/01-combined-apexlang-verification.png) records later browser inspection of this same failure type. R2 remains unmet. No packaging/deployment follows failure.

## 5. Try Classic mode and native recovery — slides 10–11

### Full SQL and effects

The native configuration switch changes only representation selection in the dedicated checkout, then verification tests the retained mixed payload. It does not change `sqlcl.version`, source definitions or database data.

```sql
project config set -name apex.apexlang -value false
project verify -verbose
```

[Executed SQL](tests/combined-classic.sql) produces [one error](tests/combined-classic-verify.log): `e24-qualify.sql` missing. [Capture 2](screenshots/02-combined-classic-verification.png) records the observed output. The same mixed candidate still fails R2.

The full native recovery SQL then stages and verifies in Classic mode:

```sql
project stage -verbose
project verify -verbose
```

[Executed SQL](tests/restage-classic.sql) and [output](tests/restage-classic.log) show stage completion and the same verify refusal. In APEXlang mode the complete recovery SQL is:

```sql
project config set -name apex.apexlang -value true
project stage -verbose
project verify -verbose
```

[Executed SQL](tests/restage-apexlang.sql) and [output](tests/restage-apexlang.log) show native warnings asking to remove Classic source/stage content, then the same one-error verification. [Capture 3](screenshots/03-native-restage-warning.png) preserves that visible warning. The warning's proposed removal would lose the required independent Classic stage. No removal or payload patch was made. Both native restage attempts left tracked source/distribution unchanged after restoring the selected mode.

## 6. Inspect the native SQL output alternative — slides 12–13

The continuation tests native changelog output selection without changing application source. The complete SQL for the initial attempt is:

```sql
project config set -name stage.generatedFormat -value sql
project stage -verbose
project verify -verbose
```

[Initial SQL](tests/sql-format-apexlang.sql) and [output](tests/sql-format-apexlang.log) record the incompatible original install entry. Native stage explicitly permits removal of install.sql or the distribution before restaging. Both recovery instructions were tried, preserving the moved originals outside the checkout. The full SQL after each recovery is:

```sql
project stage -verbose
project verify -verbose
```

[Recovery actions](tests/sql-format-native-recovery.json), [whole regeneration](tests/sql-format-regenerate.log), [install-only recovery](tests/sql-format-install-only-recovery.log) and [inventories](tests/sql-format-distribution-inventory.json) preserve the observed states. Whole regeneration omits the independent Classic payload. Install-only recovery leaves mixed verification failure. The final native Classic-mode SQL is:

```sql
project config set -name apex.apexlang -value false
project stage -verbose
project verify -verbose
```

[Classic output](tests/sql-format-classic.log) reports two errors. The isolated diagnostic branch preserves this failed native output; the current checkout returned to the original clean combined branch. Do not execute recovery instructions against a valuable distribution without preserving it. No generated payload content was patched and no target state changed. This experiment supplies no successful mixed candidate or explicit impossibility statement.

## 7. Review alternatives and remaining acceptance — slides 14–18

The [source review](oracle-sources.md) distinguishes native PROJECT documentation, development selected-file import and older source-layout statements. None establishes an explicit exact-scenario impossibility restriction. R7 therefore remains unproven. Native add-custom support does not authorize a replacement APEX staging/controller implementation. PBI-104 excludes common-format staging, separate apps/releases, bypasses and payload repair.

The [remaining-requirement audit](remaining-requirements.md) links every unfinished criterion to its attempted path, supported alternatives, exclusion/dependency and required external remedy. R1/R2 remain unresolved. R3/R4/R5 and ordered downstream qualification depend on a valid composition. No successful combined application demonstration, acceptance or closure is recorded. The next step is a documented supported Oracle remedy, qualifying explicit documentation, under the retained exact criterion. The Product Owner explicitly retained the exact criterion on continuation after the interruption. Common-format staging remains excluded.

## Capture and review limitations

Direct Terminal access was denied by the computer-use tool. Chrome application-window screenshots were cropped to actual log content, excluding unrelated tabs and session details. They were captured during subsequent log inspection, not at command execution. Screenshot evidence cannot replace native functionality. No mock application, target success screen, historical test reuse for this candidate or fabricated Product Owner reaction appears in this review.
