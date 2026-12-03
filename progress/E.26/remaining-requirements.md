# E.26 remaining-requirement and blocker audit

> Current disposition — 2026-12-03: Sprint E.26 and PBI-104 are Done by explicit Product Owner acceptance of the answer “request not supported by Oracle”. See the [closure decision](sprint_E.26_closure.md). The record below preserves the earlier criterion, findings and then-current unresolved status. Native failures and unverified functional capabilities remain unchanged; no Oracle documentation proof or delivery pass is invented.

## Exact boundary

PBI-104's success branch requires a native verified mixed release for the same app. Its alternative requires an explicit applicable Oracle documentation claim of impossibility plus native evidence. Neither branch is satisfied. [Checklist](requirements-evidence.md), [native results](sprint_E.26_tests.md), [source review](oracle-sources.md) and [design](sprint_E.26_design.md) retain authority and exact observations. Do not mark the item Done or close the sprint.

## Attempted solutions and alternatives

Frozen independent branches each pass native verification on the matching 26.3.2.330.1443 build. Fresh combined verification fails on the other representation's expected path under both true/false global modes. Native restage under both modes leaves that failure. APEXlang stage explicitly asks to remove the Classic source and stage. Exact commands/results are in the linked native logs. The initial local-main branch error was fixed and is not the final blocker. Configuration table-print failures were tried with multiple options and a direct terminal session; direct metadata and native set work, so that display issue is not a reason to stop.

The native export type can retain readable APEXlang beside SQL. That creates two representations, but the readable files are supplemental and are not an independently staged APEXlang contribution. Native mode switching and restaging were actually tried and fail combined verification. Source layout documentation does not add a per-controller format switch. Both frozen full snapshots independently omit the other intended edit, so merely changing install order also supplies no preservation proof.

Standalone `apex import -files` is documented and available on APEX 26.2. Using it to assemble source in development followed by a full PROJECT export would convert contributions to a common representation before staging, expressly excluded. Using custom install SQL for selected files would implement a custom substitute for the native APEX staging/controller path and would not make the existing independent PROJECT stages pass verification. PBI-104 and P1.4 prohibit that substitution. These are contractual exclusions, not unimplemented allowed alternatives.

Native `stage add-custom` supports custom SQL, but that generic extension is no documentation that the two native APEX controllers support mixed semantics. Hand-writing controllers, changing their generated imports, adding artificial expected files or suppressing the verify check are expressly prohibited. Two applications or separate releases are expressly excluded. Removing the legacy directories as the native warning requests drops the independently staged Classic delivery. No such bypass was implemented.

The current Oracle changelog lists 26.3.2, already selected. No newer documented fix is available in that source. Silently selecting an earlier tool against current metadata violates NFR-5, and APEXlang PROJECT support only begins at 26.2. A future vendor fix or a vendor-documented regular path needs review, compatible pins and full fresh qualification. No upgrade or production adoption is claimed.

Published Oracle PROJECT, APEXlang, source-layout, selected-file and release sources were reviewed. None supplies the explicit exact-scenario restriction required by R7. The community lead points to older forum commentary and cannot establish the exact build/scenario. Retrieval failures and retries are recorded in the source review and chat. Documentation silence cannot be promoted into impossibility.

## Every unfinished outcome

R1/R2: no successfully verified combined native composition. Required external change: Oracle supplies a documented supported method or corrected native implementation preserving independently staged mixed formats. The Product Owner retained the exact criterion, so scope substitution is excluded.

R3/R4: package, deploy, safe repeat, combined behavior and retained-data proof depend on R1/R2. No native release or target change was made from failing inputs. Neither historical single-format behavior nor a diagnostic source check can qualify these requirements.

R5: native stale hash detection exists historically, but corrected mixed revalidation requires the same unavailable successful path. The overlap source was freshly compiled and verified: compiler success, then native stale payload-hash refusal in addition to the mixed-format error. Returning to the pre-overlap combined source removes the stale edit but still cannot establish corrected mixed delivery. [Fresh diagnostic](tests/overlap-diagnostic.log) preserves that partial observation; it is not marked accepted protection.

R7: requires an applicable explicit authoritative Oracle documentation passage. A vendor clarification in qualifying documentation may resolve this branch, but no such passage was found. Report remains unresolved, not technical impossibility accepted.

A3 and B1/B2/B3: success branch blocked at native verification. The prescribed gate order prevents passing downstream qualification over failed A3. No new product helper was created whose independent unit tests remain to fix. Documentation, archive, gallery, presentation and reproducer publication checks continue independently, but cannot turn A3 green.

Live combined application demonstration and sprint acceptance/closure depend on a working qualified path or accepted R7 result. Current demonstration shows real native refusal and delivered investigation artifacts only. The deck and manual clearly preserve that distinction. No Product Owner acceptance reaction is invented.

## Decision boundary

AGENTS native responsibility rule and [P1.4](../../RUPStrikesBack.patch/RUP_patch.md#p14-use-core-technologies-in-their-native-areas) require stopping implementation and reporting a native technology/requirement mismatch before substitution. The next useful delivery step requires a vendor-documented supported mixed path/fix, the qualifying explicit impossibility documentation, or a Product Owner scope decision. Maintain PLAN Progress and resumable source; do not invent a Blocked lifecycle state or close unfinished work. No request to send a vendor message is inferred.

## Continuation decision — 2026-12-03

After the interrupted attempt, the Product Owner explicitly directed: “Retain the exact criterion”. The earlier scope question is resolved. No alternative representation, custom staging or reduced acceptance is authorized. The native mismatch remains unresolved. The supported history snapshot immediately after continuation preserves both attempts within its stated accessible coverage.

## Additional native SQL output-mode experiment

The continuation tested the native `stage.generatedFormat=sql` alternative while retaining the exact criterion. [Oracle-shipped setting descriptions](tests/bundled-setting-descriptions.json) expose SQL/Liquibase output formats and the global APEXlang source-of-truth mode. These descriptions do not promise mixed staging or explicitly declare it impossible.

The [initial SQL-format attempt](tests/sql-format-apexlang.log) refuses the old XML install entry and reports three verification errors. Its native error instructs removal of install.sql or the distribution before restaging. Both recovery options were actually tried with preserved originals and no payload-content edits. [Whole-distribution regeneration](tests/sql-format-regenerate.log) reports one scaffold error, but also omits the independently staged Classic payload entirely. [Install-only regeneration](tests/sql-format-install-only-recovery.log) preserves the original stages but reports two errors, including the same mixed missing-path error. [Classic mode](tests/sql-format-classic.log) likewise reports two errors, including missing e24-qualify.sql. The missing SQL APEX changelog is an additional observed error.

[Recovery actions](tests/sql-format-native-recovery.json) and [distribution inventories](tests/sql-format-distribution-inventory.json) establish exactly what moved/generated and that source definitions stayed unchanged. The missing-next scaffold on whole regeneration is recoverable in principle and is not asserted as the external blocker. Restoring scaffold alone cannot restore the independently staged contribution that native regeneration omitted. No release/package/deploy follows these failed candidates.

The failed output is committed separately on diagnostic branch e26-sql-format in the sprint repository. The working checkout is clean on the original e26-combined branch. The [diagnostic index](tests/native-diagnostics-index.json) separately records these four new runs and hashes, preserving the original eleven observations. R1/R2 remain unmet and R7 remains unproven.

## Retry audit after fd7618f8

The next continuation retains the exact criterion and supplies no vendor fix, native supported path or qualifying documentation passage. Rechecked the actual combined source checkout against its recorded commit and clean state, all15 diagnostic log hashes/error counts and root publication equality. [Retry audit](tests/retry-state-audit.json) records the observations. No new native execution is claimed: repeating the identical failing candidate would add no changed-input qualification or remedy. The prior failures remain applicable to that exact source/toolchain.

The current Oracle [changelog](https://www.oracle.com/tools/sqlcl/sqlcl-changelog.html) and [PROJECT reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html) were reopened on2026-12-03. The changelog still identifies26.3.2 as latest; the command reference supplies no exact mixed-composition remedy or explicit impossibility passage. This is a bounded source-review observation, not proof of impossibility. R7 remains unmet. The original authority, failure/recovery evidence and external remedy for each unfinished outcome remain those recorded above.

Independent documentation repair added a consolidated native-log Artifacts index to the test report. Chat history includes the preceding final response and this retry, with limits. No source, toolchain, acceptance criterion or lifecycle transition changed. Under the retained criterion, further functional qualification requires the supported native remedy or qualifying authoritative passage already identified. A process-exit-0 continuation alone supplies neither.
