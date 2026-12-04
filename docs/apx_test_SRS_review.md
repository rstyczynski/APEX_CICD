# apxTest SRS consistency review

Review date: 2026-12-03. Reviewed against the Product Owner's decisions in this discussion, current backlog acceptance and retained implementation.

## Result

The [apxTest SRS](apx_test_SRS.md) now explicitly covers the agreed mandatory capabilities, including all four interface paths, native testing/reporting, content-based evidence, policy/modes, modules, gates, pipeline deferral and verified reuse. PBI-094/095 remain mandatory. Agent-assisted authoring remains optional and broader test levels remain future scope for apxTest; existing release and application validation obligations are preserved.

One mandatory delivery gap lacked its own acceptance item: the public callable JavaScript interface. [PBI-118](../BACKLOG.md#pbi-118-expose-shared-apxtest-capabilities-through-a-javascript-api) now records it as Proposed. Existing internal exports are implementation reuse points, not proof of a documented public API. No new runtime behavior or sprint assignment is claimed.

## Findings and corrections

| Priority | Finding | Correction |
| --- | --- | --- |
| P1 | JavaScript access was mentioned as design work, absent from the mandatory interface row and without a public-API PBI | All CLI/PLSQL/JavaScript/Action paths are explicit; PBI-118 closes acceptance traceability. API implementation remains pending |
| P1 | The unconditional staged-content sentence could imply every commit needs matching local results, contradicting PBI-109 deferral and unrestricted hooks | Matching is required when associating/reusing existing results. Mode rules govern commit admission; allowed deferred tests remain pending |
| P1 | Unit-test scope could be read as dropping native fresh/upgrade/repeat qualification already required by PBI-089 AC-17 | Added an explicit native delivery boundary preserving packaged release and retained-data checks; no new apxTest orchestrator |
| P2 | SRS lacked explicit actors and actor-goal journeys required by local RUP analysis policy | Added AT-A1–5 and AT-UC1–6, including developer, reviewer, policy maintainer, Actions and JavaScript caller |
| P2 | Older committed-source requirements and new dirty-source testing could be treated as conflicting universal preconditions | PBI-105 is an additional execution path; committed evidence still requires matching contents. Dirty detection and `--base` do not imply dirty/arbitrary-commit execution is implemented |
| P2 | Mandatory baseline protections were summarized too broadly to reliably preserve during new gate work | Made immutable independently approved policy/inventory, complete native accounting, partial-scope rejection, nonzero refusal, honest no-test results and evidence fields explicit |
| P2 | Runtime, toolchain, setup and cleanup requirements were largely implicit | Restated no Python/AI utility runtime, source-specific SQLcl compatibility, pinned prerequisites, declared private inputs, bounded execution and unrelated-data preservation |
| P2 | PBI-090 attribution and PBI-101 compatibility were described as evidence but not explicitly named mandatory obligations | Included them in the mandatory baseline, preserving their bounded delivered scopes |

## Requirement coverage

The backlog owns each Test criterion. The SRS organizes those obligations; this table does not replace acceptance tests or mark Proposed items Done.

| Agreed requirement | Backlog coverage | SRS location |
| --- | --- | --- |
| Shared CLI/Action verification, real workflows, developer dispatch and authenticated candidate acceptance | PBI-089 AC-1, 13–14, 16, 19–20 | [Interfaces](apx_test_SRS.md#native-responsibilities-and-interfaces), [journeys](apx_test_SRS.md#user-journeys) |
| Native tests/suites/hooks, deterministic selection, complete inputs, inventory and reports | PBI-089 AC-2–12, 15, 18, 20 | [Source/evidence](apx_test_SRS.md#source-identity-and-evidence), [files/modules](apx_test_SRS.md#files-modules-and-commit-modes), [native gates](apx_test_SRS.md#native-results-coverage-and-gates) |
| Executing-tool identity, qualified APEXlang path and native release boundaries | PBI-090, PBI-101; PBI-089 AC-17 | [Baseline](apx_test_SRS.md#delivered-baseline), [delivery requirements](apx_test_SRS.md#native-delivery-and-operational-requirements) |
| Actual exports, dirty work and named/older commits | PBI-093, 105 | [Source/evidence](apx_test_SRS.md#source-identity-and-evidence) |
| Developer-controlled native recording and effective CLI options | PBI-094, 116 | [Interfaces](apx_test_SRS.md#native-responsibilities-and-interfaces) |
| Mandatory verified reuse, original provenance and explicit fresh execution | PBI-095 | [Source/evidence](apx_test_SRS.md#source-identity-and-evidence) |
| Project policy, permanent/conditional exclusions, modes and pipeline deferral | PBI-106–109 | [Files/modules/modes](apx_test_SRS.md#files-modules-and-commit-modes) |
| Native metrics/thresholds, approved pipeline overrides and HTML artifacts | PBI-110–111, 115 | [Native gates](apx_test_SRS.md#native-results-coverage-and-gates) |
| Direct object testing without artificial coverage percentages | PBI-112 | [Object applicability](apx_test_SRS.md#native-results-coverage-and-gates) |
| File grouping for independent module gates and file-to-test selection | PBI-113–114 | [Modules](apx_test_SRS.md#files-modules-and-commit-modes), [gates](apx_test_SRS.md#native-results-coverage-and-gates) |
| Proposed native APEX reference analysis and missing-mapping reports | PBI-121 | [Reference analysis](apx_test_SRS.md#proposed-native-apex-reference-analysis) |
| Public JavaScript access using shared logic | PBI-118 | [Interfaces](apx_test_SRS.md#native-responsibilities-and-interfaces), [roadmap step 3](apx_test_SRS.md#implementation-roadmap) |
| Optional agent-assisted native tests; author-owned assertions; AI-independent execution | PBI-117 | [Roadmap](apx_test_SRS.md#implementation-roadmap) |

## Remaining gaps and decisions

| Open detail | Boundary already agreed | Required resolution |
| --- | --- | --- |
| Public JavaScript API and native PL/SQL recording mechanism | Both interfaces are mandatory; share implementation/evidence rather than duplicate native execution | Define and qualify contracts under PBI-118/094. Calling native `ut.run` alone currently does not generate apxTest evidence |
| Overlapping module ownership | The Product Owner confirmed that module and test gates apply independently, every applicable gate must pass, and an approved override changes only its target | Specify how PBI-113 handles overlapping file ownership when determining the affected modules |
| Configuration schema, mode defaults and exclusion migration | Requested names remain `.asptest/config.yaml` and `.asptestignore`; current `.testignore` is existing behavior | Define schema, conditional-exclusion semantics and compatibility/migration under PBI-106–108; no new syntax/defaults are already implemented |
| Native metrics, reporters, selectors and threshold scope | Native measurements only, complete declared scope, no fabricated table/condition coverage | Qualify exact report formats/options and per-object/module denominators under PBI-110/114–116; project threshold values remain policy choices |
| Dirty/historical environment preparation | Selected database definitions and toolchain must match source without overwriting current work | Qualify the declared preparation paths under PBI-093/105 rather than generalize E.5/E.6-specific adapters |
| Real-project adoption | [PBI-120](../BACKLOG.md#pbi-120-pilot-apxtest-with-an-outside-developer-on-their-own-application) records the agreed independent developer pilot and its exit criterion | Assign ownership and schedule the pilot before claiming an adoption commitment |

These are explicit delivery/design gaps. They do not make mandatory capabilities optional. Existing root PBI-089/090/092 statuses intentionally differ from their completed bounded sprint records; use the [capability audit](apxtest-capability-audit.md), not status labels alone, for implemented scope.

## Evidence and validation

Code inspection covered the E.25 verifier CLI, shared core, Action metadata/entrypoint, native runner, prepared adapter and prior capability audit. The CLI currently has run/verify and fixed options, rejects dirty relevant inputs, and invokes JUnit reporting. The Action calls the shared verifier; internal CommonJS exports exist. There is no qualified public JavaScript API, recording command, native option pass-through, module/mode configuration or coverage-reporter execution in those inspected paths.

The [retained 52-test receipt](apxtest-capability-audit/receipt.json) remains applicable to the unchanged audited executable snapshot; this documentation review is not a new Oracle/CI run. Validation checks local links/anchors, complete roadmap PBI coverage, the new item's format, preserved prior criteria/statuses and source/report hashes. No runtime tests were added or repeated for these documentation changes.
