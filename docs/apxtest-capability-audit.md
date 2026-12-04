# apxTest implemented capability audit

Audit date: 2026-12-03. Scope: retained apxTest implementation and delivery history through E.25.

## Finding

The inspected implemented user capabilities already had parent backlog requirements before their retained implementation commits. No missing requirement justifies a new retrospective PBI. No identifiers were renumbered and no historical statuses were changed. The traceability problem was that PBI-089 bundles twenty acceptance sections, including the mandatory GitHub Action.

[BACKLOG](../BACKLOG.md) owns requirements and individual Test criteria. The [apxTest SRS](apx_test_SRS.md) serves as the development contract for coordinated mandatory scope and future delivery intent. This register makes implemented behavior discoverable without duplicating those items. [README](../README.md#apxtest-srs) links both documents.

## Historical checks

Times below are Europe/Warsaw. Git records establish retained requirement and implementation order; they do not prove when an uncommitted edit was first written.

| Requirement | First retained declaration | Retained implementation | Finding |
| --- | --- | --- | --- |
| PBI-089, including all twenty acceptance sections | Root `a2d3f10f`, 2026-12-01 16:41 | Root `c3757035`, 17:01; native-attestation correction `38d9c77c`, 18:08 | Declaration is an ancestor of implementation |
| PBI-090 executing-tool attribution | Root `3cf3742b`, 2026-12-01 23:48 | Root/E.22 `41b4d587`, 2026-12-02 00:12 | Declaration is an ancestor of implementation |
| PBI-101 APEXlang selection and freshness | Root `462999f7`, 2026-12-02 17:54 | E.24 verifier `8b368684`, 20:29; retained controller `a0299d6e`, 20:36 | Requirement predates retained native adapter qualification |
| BUG-1 platform-cleanup failure propagation | Root bug registration `31cb35cd`, 2026-12-02 21:57 | E.25 verifier `5ec1dc60`, 22:03; root evidence `dcdbf621`, 22:28 | Recorded defect precedes retained fix; existing PBI-089 cleanup obligations apply |

The first PBI-089 revision already required the action, shared verifier, independent policy, scoped fingerprints, native discovery, authenticated publisher, manual workflow dispatch and release qualification. Its existing requirements were not retroactively inferred from today's code. E.21's later hidden-index, symlink, database-baseline and runner-identity fixes repair those requirements; their [defect record](../progress/E.21/sprint_E.21_bugs.md) and [corrections](../progress/E.21/sprint_E.21_corrections.md) retain the failed earlier behavior.

## Implemented capability register

AC means the numbered acceptance section of [PBI-089](../BACKLOG.md#pbi-089-provide-apxtest-for-single-change-and-bulk-test-verification). All entries describe bounded laboratory implementation, not general production readiness.

| Capability | Existing requirement | Implementation and evidence |
| --- | --- | --- |
| JavaScript CLI with run/verify and no Python/AI runtime dependency | AC 1 | [CLI](../sprint-work/E.22/bin/apxTest.cjs), [package](../sprint-work/E.22/package.json) |
| Immutable base/candidate identities and merge-base file comparison | AC 2–3 | [Git reads and selection](../sprint-work/E.22/lib/core.cjs) |
| Deterministic explanation, rule locations and deduplicated suites | AC 4, 7 | Core selection; [native operating reference](../progress/E.21/user_manual.md) |
| Git-ignore-style tracked-file exclusions, dependency-conflict refusal and honest no-test result | AC 5 | Core selection and CLI |
| Native annotated tests, suite/package/test selectors and hooks | AC 6–7 | [Oracle runner](../sprint-work/E.22/lib/oracle.cjs), native manual |
| Full run of every registered required suite | AC 15 | CLI all-mode, core inventory checks |
| Complete declared dependency scope and path/mode/content fingerprints | AC 8, 13 | Core snapshots; E.21 corrected source tests |
| Detection/refusal of dirty index/worktree inputs and unbound scoped links | AC 2–3, 8, 12–13 | Core committed/worktree/index comparisons; E.21 corrections |
| Evidence remains valid after unrelated changes when relevant scope matches | AC 2, 13 | Core verifier contracts; does not automatically avoid a new run |
| Independent immutable policy; candidate cannot approve weakened mappings | AC 9 | Core context and policy verification |
| Required/discovered/executed inventory checks, zero-test and partial-scope rejection | AC 6, 9, 13 | Core native XML/inventory verifier |
| JUnit outcomes, log digests, run identity, time, source/environment/tool metadata | AC 11 | CLI evidence writer, Oracle runner, core verifier |
| Missing, altered, failed, disabled or incomplete results prevent acceptance | AC 9, 11, 13 | Core verifier; [real CLI/action matrix](../progress/E.21/tests/directory-action-contracts.json) |
| Input and executing-runner stability across execution | AC 8, 12–13 | CLI before/after snapshots and core verifier |
| Isolated fixtures, source/database definition correspondence and scoped cleanup | AC 10, 12 | [Definition extractor](../sprint-work/E.22/lib/definitions.cjs), [prepared adapter](../sprint-work/E.22/lib/prepared.cjs), E.21 independent-baseline corrections |
| Same verification logic in CLI and reusable GitHub Action | AC 1, 13, 19 | [Action metadata](../sprint-work/E.22/action/action.yml), [entrypoint](../sprint-work/E.22/action/index.cjs), real decision matrix |
| Native GitHub/Sigstore publisher, workflow, controller, run and candidate authentication | AC 14, 19 | [Authentication adapter](../sprint-work/E.22/lib/auth.cjs); E.21 real unauthorized-publisher rejection |
| Real PR and manually dispatched workflows with current proposed-merge binding | AC 16, 19–20 | [Candidate binder](../sprint-work/E.22/platform/bind.cjs), [workflow](../sprint-work/E.22/.github/workflows/testing.yml), E.21 hosted evidence |
| Native packaged fresh/upgrade/repeat checks and retained-data validation alongside testing | AC 17–20 | [Native qualification workflow](../sprint-work/E.22/.github/workflows/native.yml), [E.22 closure](../progress/E.22/sprint_E.22_closure.md) |
| Attributable executing version, package identity and before/after runner hashes | [PBI-090](../BACKLOG.md#pbi-090-record-the-apxtest-version-in-test-evidence); AC 11 | [Version implementation](../sprint-work/E.22/lib/version.cjs), E.22 actual two-version qualification |
| Audited validation partitions and removal of duplicated contract work | [PBI-092](../BACKLOG.md#pbi-092-shorten-sprint-validation-while-preserving-required-coverage) | [E.22 regression audit](../progress/E.22/sprint_E.22_regression_audit.md), E.22 closure; development-process capability, not a coverage metric |
| Bounded APEXlang inputs, source freshness and actual page-process failure/correction | [PBI-101](../BACKLOG.md#pbi-101-validate-apexlang-aware-test-selection-and-evidence-freshness), PBI-097/102 | [E.24 requirement evidence](../progress/E.24/requirements-evidence.md), [E.25 source identities](../progress/E.25/source-state.json) |
| Outer platform cleanup must succeed even when authenticated reports pass | AC 12, 19; [BUG-1](../BUGS.md#bug-1--platform-cleanup-failure-can-leave-pr-testing-green) | [Exact E.25 workflow](https://github.com/rstyczynski/APEX_CICD_E.25-verifier/blob/5ec1dc60f830630f73bf911a3abd1d0506647fd5/.github/workflows/testing.yml); actual fault/clean runs in BUGS |

Inherited generic delivery support checks remain under PBI-087, not a second apxTest verifier requirement. SQLcl lifecycle steps belong to native delivery qualification, not an implemented apxTest deployment framework.

## What remains proposed

Existing behavior does not complete the newer items. Dirty-input detection is not dirty-input execution (105); scoped evidence validity is not automatic execution avoidance (095); native utPLSQL test execution is not developer-controlled SQL recording (094) or native CLI option pass-through (116). Existing `.testignore` is not the proposed `.asptestignore` configuration/mode contract (106–109). The narrow APEXlang prepared-source path does not complete the general exported-source journey (093).

Native JUnit execution does not implement native coverage thresholds or HTML artifacts (110/115). Shared suite scopes are not named modules or module gates (113/114). Existing fixed rejection rules are not configurable pipeline gate overrides (111). Native DML capability does not complete the explicit direct-object qualification matrix (112). Agent-assisted generation remains proposed (117). The [development roadmap](apx_test_SRS.md#implementation-roadmap) retains these obligations.

The later [SRS review](apx_test_SRS_review.md) registers PBI-118 for the agreed public JavaScript interface. Internal callable exports exist, but a documented public API with equivalent native execution/evidence behavior is not a qualified delivered capability. This is future work, not a missing historical implementation requirement or a change to the audit's source/test receipt.

## Verification and limits

Fresh local check: `node --test --test-reporter=tap test/*.test.cjs` from the E.25 verifier checkout at `56a1a8911d783c196a12b2e4be0e45a13d5612f7`, apxTest 0.3.0, Node v26.4.0: **52 passed, 0 failed, 0 skipped, 0 cancelled**. The [TAP report](apxtest-capability-audit/contract-tests.tap) and [receipt](apxtest-capability-audit/receipt.json) retain exact source/report hashes and chronological checks. The source checkout was tracked-clean.

These are local JavaScript contracts, including explicitly mocked provider interactions. They do not constitute fresh Oracle execution, a new hosted publisher qualification or full sprint regression. Native and hosted claims above refer to their original retained executions and scopes. Root PBI-089/090/092 deliberately remain Proposed while their sprint records track bounded delivery; this audit does not reinterpret those statuses.
