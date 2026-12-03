# E.26 native verification results

> Current disposition — 2026-12-03: Sprint E.26 and PBI-104 are Done by explicit Product Owner acceptance of the answer “request not supported by Oracle”. See the [closure decision](sprint_E.26_closure.md). The record below preserves the earlier criterion, findings and then-current unresolved status. Native failures and unverified functional capabilities remain unchanged; no Oracle documentation proof or delivery pass is invented.

## Scope and actual outcome

PBI-104 remains unmet. [Design](sprint_E.26_design.md) owns the P15 selection and [checklist](requirements-evidence.md) owns requirement coverage. These are fresh native feasibility executions on the frozen synthetic E.25 branch inputs in the new E.26 checkout, not a new successful combined release. SQLcl release 26.3.2.0/build 26.3.2.330.1443 matched project metadata before every lifecycle command through the existing guarded invocation helper. Private saved profile e25-target remains outside checkout. No deployment, import, schema mutation or data changes were performed.

## Executed checks

Classic branch b714a54 and APEXlang branch cb2575f each pass native verification with zero errors: [Classic](tests/classic-verify-corrected.log), [APEXlang](tests/apexlang-verify.log). This proves independently valid stages only. First Classic verification failed because bundle cloning created only remote main, and native PROJECT required local refs/heads/main. Creating local main at the frozen baseline fixes that reproducibly. [Initial diagnostic](tests/classic-verify-verbose.log) is retained, not counted as a product defect or final outcome.

Combined pre-overlap revision 7e2c40a fails in [APEXlang mode](tests/combined-apexlang-verify.log): `ApexChangelogFilesValid`, missing `f812103/`. [Classic mode](tests/combined-classic-verify.log) fails the same check, missing `e24-qualify.sql`. Each run reports exactly one error. Source/stage matching and SQLcl version checks otherwise pass. These failures directly prevent R2 successful verification, and leave R1/R3/R4/R5 unverified.

Native [Classic restage](tests/restage-classic.log) completes but verify still fails. Native [APEXlang restage](tests/restage-apexlang.log) warns to remove the legacy source/stage directories and still fails verify. Removing that independent stage would violate R1/R6. No fake file, generated-controller edit or check suppression was attempted.

[Built-in help](tests/native-inspect.log) exposes native options. Configuration display fails in scripted sessions with a native `String.repeat` negative-count exception, retained in [debug output](tests/config-mode-help.log). Specific-property, full, verbose, nonverbose, wider-lines and connected retries do not repair its renderer. Metadata remains readable directly and native config set/verification work. This convenience display defect does not establish a delivery blocker.

## Mandatory gates and remaining work

A3 success branch cannot pass because combined native verification fails. IT-1 deployment/repeat/preservation and IT-2 corrected mixed revalidation have no qualified upstream composition. IT-3 cannot pass without the explicit applicable documentation passage. Dependent B1/B2/B3 qualification has not run, preserving mandatory order. No passing historical gate is reused to attest this candidate. Independent document/gallery/archive/package checks are recorded separately and do not replace functional gates.

See the [remaining-requirement audit](remaining-requirements.md), [Oracle source review](oracle-sources.md), [walkthrough](sprint_E.26_increment_demo.md) and [gallery](screenshots/index.html). No sprint closure or successful handover acceptance is recorded.

## Fresh overlap diagnostic on continuation

The preserved overlap branch f790630 passes native APEXlang compilation, but [native verification](tests/overlap-diagnostic.log) reports two errors: the existing mixed-format missing-path error and an APEXlang source/staged payload-hash mismatch. Returning through Git to the pre-overlap combined source removes the stale edit. [Reverification](tests/overlap-return-to-combined.log) retains the mixed native boundary. This diagnostic establishes same-format source/stage hash checking only. It does not prove semantic conflict detection across formats, successful corrected mixed revalidation, deployment or data preservation.

[Direct current source inspection](tests/source-intentions.json) hashes each inspected source/staged file and records the two intentions separately. The Classic SQL carries the Hello edit without the World rename. APX carries the World rename without the Hello edit. No target overwrite was performed or inferred. The [manual](user_manual.md) and [walkthrough](sprint_E.26_increment_demo.md) remain the operating entry points.

The [native diagnostic index](tests/native-diagnostics-index.json) checks exact hashes and counts for all eleven qualification/rehearsal/overlap observations. Four independent-format runs report zero errors, six mixed runs report one, and the overlap run reports two. These counts describe the experiment and do not make a failed combined acceptance test pass.

## Additional native SQL output-mode experiment

The continuation tested the native `stage.generatedFormat=sql` alternative while retaining the exact criterion. [Oracle-shipped setting descriptions](tests/bundled-setting-descriptions.json) expose SQL/Liquibase output formats and the global APEXlang source-of-truth mode. These descriptions do not promise mixed staging or explicitly declare it impossible.

The [initial SQL-format attempt](tests/sql-format-apexlang.log) refuses the old XML install entry and reports three verification errors. Its native error instructs removal of install.sql or the distribution before restaging. Both recovery options were actually tried with preserved originals and no payload-content edits. [Whole-distribution regeneration](tests/sql-format-regenerate.log) reports one scaffold error, but also omits the independently staged Classic payload entirely. [Install-only regeneration](tests/sql-format-install-only-recovery.log) preserves the original stages but reports two errors, including the same mixed missing-path error. [Classic mode](tests/sql-format-classic.log) likewise reports two errors, including missing e24-qualify.sql. The missing SQL APEX changelog is an additional observed error.

[Recovery actions](tests/sql-format-native-recovery.json) and [distribution inventories](tests/sql-format-distribution-inventory.json) establish exactly what moved/generated and that source definitions stayed unchanged. The missing-next scaffold on whole regeneration is recoverable in principle and is not asserted as the external blocker. Restoring scaffold alone cannot restore the independently staged contribution that native regeneration omitted. No release/package/deploy follows these failed candidates.

The failed output is committed separately on diagnostic branch e26-sql-format in the sprint repository. The working checkout is clean on the original e26-combined branch. The [diagnostic index](tests/native-diagnostics-index.json) separately records these four new runs and hashes, preserving the original eleven observations. R1/R2 remain unmet and R7 remains unproven.

## Artifacts

Consolidated execution-log navigation required by the canonical manager Phase5 inline audit. These include native help, repaired setup failures and diagnostics as well as acceptance-related observations. A listed log is not a passing gate. The [diagnostic hash/count index](tests/native-diagnostics-index.json) separately identifies the fifteen qualification/rehearsal/overlap/SQL-format observations. No A3/B qualification log is invented.

- [apexlang-verify.log](tests/apexlang-verify.log)
- [classic-verify-corrected.log](tests/classic-verify-corrected.log)
- [classic-verify-verbose.log](tests/classic-verify-verbose.log)
- [classic-verify.log](tests/classic-verify.log)
- [combined-apexlang-verify.log](tests/combined-apexlang-verify.log)
- [combined-classic-verify.log](tests/combined-classic-verify.log)
- [config-mode-help.log](tests/config-mode-help.log)
- [config-tty.log](tests/config-tty.log)
- [native-config-connected.log](tests/native-config-connected.log)
- [native-config-plain.log](tests/native-config-plain.log)
- [native-config.log](tests/native-config.log)
- [native-inspect.log](tests/native-inspect.log)
- [overlap-diagnostic.log](tests/overlap-diagnostic.log)
- [overlap-return-to-combined.log](tests/overlap-return-to-combined.log)
- [rehearsal-apexlang.log](tests/rehearsal-apexlang.log)
- [rehearsal-classic.log](tests/rehearsal-classic.log)
- [rehearsal-combined.log](tests/rehearsal-combined.log)
- [restage-apexlang.log](tests/restage-apexlang.log)
- [restage-classic.log](tests/restage-classic.log)
- [sql-format-apexlang.log](tests/sql-format-apexlang.log)
- [sql-format-classic.log](tests/sql-format-classic.log)
- [sql-format-install-only-recovery.log](tests/sql-format-install-only-recovery.log)
- [sql-format-regenerate.log](tests/sql-format-regenerate.log)
