# apxTest Software Requirements Specification

Baseline: 2026-12-03. Product Owner direction recorded in this development discussion.

## Purpose and authority

Make testing an enforceable contract between application source, native tests and delivery policy. Every relevant file must be accounted for under that policy, and accepted evidence must prove that the required tests and native coverage gates apply to the exact relevant contents. Git commit identities associate results with history; tested-content fingerprints establish what those results describe.

Developers retain native utPLSQL control while apxTest makes scope, pending work, exclusions, evidence validity and acceptance decisions explicit. On a shared branch, the local pre-PR run defaults to the developer’s own committed changes plus staged and unstaged work in their checkout. Developers can include selected additional committers or all committers, run the tests required for that scope, inspect effective gates and commit the resulting evidence. CI uses the same verifier to reuse qualifying work for the current merge candidate. A reusable GitHub Action is a mandatory product interface, not an optional integration.

This apxTest SRS serves as the development contract for agreed capabilities and the implementation roadmap. [BACKLOG](../BACKLOG.md) owns each PBI's acceptance criterion and Product Owner ordering; this document owns their coordinated delivery intent. The [project SRS](srs.md#e21-test-evidence-elaboration) retains wider product requirements, [architecture](architecture.md#native-technology-responsibilities) retains technology responsibilities, and the [test profile](test-profile.md#deliberate-validation-design) retains validation rules. [README](../README.md#apxtest-srs) is the project entry point. Sprint assignment and execution remain in the existing planning artifacts; this contract starts no sprint and claims no feature completion.

The [SRS consistency review](apx_test_SRS_review.md) records discussion/backlog/code traceability, corrected contradictions and remaining design decisions.

## Actors

| Actor | Goal |
| --- | --- |
| AT-A1 Developer and test author | Define native tests, run unfinished or historical work, record/reuse evidence and inspect reports |
| AT-A2 Integration or release reviewer | Accept only the current candidate with complete trustworthy results and satisfied effective gates |
| AT-A3 Project policy maintainer | Maintain approved mappings, modules, exclusions, supported tools and gate settings |
| AT-A4 GitHub Actions | Invoke shared apxTest verification, retain authenticated artifacts and enforce required candidate checks |
| AT-A5 JavaScript caller | Invoke documented apxTest operations and consume the same results and decisions programmatically |

## User journeys

| Journey | Primary actor and trigger | Main flow and success criterion |
| --- | --- | --- |
| AT-UC1 Test current work | AT-A1 has source changes and a declared test environment | Explain/select, establish source/database correspondence, execute and inspect native reports; evidence identifies stable tested contents, or execution reports the mismatch/failure |
| AT-UC2 Test a named revision | AT-A1 selects a current or older commit | Resolve immutable source, use matching qualified tools/target and execute; retain attributable results without overwriting current work |
| AT-UC3 Use native or JavaScript interfaces | AT-A1 or AT-A5 needs native options or automation | Run through CLI, recorded native PL/SQL or the JavaScript API; preserve effective options, reports, scope and equivalent verification decisions |
| AT-UC4 Commit or defer tests | AT-A1 prepares a commit | Apply mode/mapping rules; associate existing results only when staged contents match, or retain defined tests as pending CI execution; never claim an unexecuted test passed |
| AT-UC5 Validate integration or release | AT-A2 requests acceptance; AT-A4 executes the workflow | Bind the current proposed merge, verify reusable results through the Action and execute the remaining required tests and publish acceptance only when effective gates, authenticity and cleanup succeed; failures block acceptance |
| AT-UC6 Change project policy | AT-A3 changes mappings, modules, exclusions or gates | Review/approve the policy independently, explain its effective values and require applicable fresh evidence; a candidate cannot approve weakened requirements for itself |
| AT-UC7 Inspect a whole export | AT-A1 wants to find gaps in an exported project | Inspect every file, including unchanged and excluded files, and see its mapped tests and the freshness of each result. An unchanged, unmapped file remains visible even when all tests selected by the latest change pass. |
| AT-UC8 Check changes before opening a PR | AT-A1 prepares a branch for a target branch | Check mappings for the developer’s commits and local edits by default, optionally include named or all committers, run the applicable tests against the intended merge and commit scoped gate evidence for CI. |

The detailed source, failure, deferral and gate rules below apply across these journeys. Optional agent-assisted authoring supports AT-A1 under PBI-117 and does not replace that actor's responsibility for expected behavior.

## Mandatory capabilities

Mandatory describes the complete product obligation, including behavior already demonstrated. Delivered status does not make an obligation optional. The roadmap below orders unfinished implementation; it is not the full list of mandatory capabilities.

| Mandatory capability | Obligation |
| --- | --- |
| CLI, PL/SQL, JavaScript and reusable GitHub Action | Native access or recording and shared verification; actual workflows invoke the action as a visible required step |
| Native test access | Developer-authored tests, native discovery/hooks/reporters, selective and full runs, native SQL recording and CLI option pass-through |
| Source and database identity | Actual exported application source, dirty inputs and named commits, matching database definitions and compatible pinned tools |
| Evidence | Content fingerprints, effective options/policy, native reports, executing-tool version, integrity, freshness, scope and cleanup verification |
| Verified reuse | Reuse verified local and committed developer results in local and CI runs; preserve original execution provenance and explicit fresh execution |
| File and module accountability | Reviewed mappings, shared dependencies, protection patterns and explicit permanent/conditional exclusions |
| Configurable acceptance | Native test-result and coverage gates, per-module decisions and attributable pipeline overrides |
| Developer workflow | Pre-PR coverage of every changed path in the selected committer scope, restricted/relaxed/unrestricted hooks and tests visibly deferred to CI without being reported as passed |
| Reports | Retained machine-readable native results and accessible native HTML coverage |
| Pipeline enforcement | Fresh complete authenticated integration/release-candidate validation; failures and incomplete work cannot authorize acceptance |

[PBI-089](../BACKLOG.md#pbi-089-provide-apxtest-for-single-change-and-bulk-test-verification) defines the original CLI/action/native-test/evidence contract. PBI-090 executing-version attribution and PBI-101 bounded APEXlang compatibility remain mandatory baseline obligations; PBI-093–095, PBI-105–116, PBI-118 and PBI-123 extend mandatory scope. PBI-117 remains optional agent-assisted authoring. Broader test levels remain future scope for apxTest, without removing existing application-delivery checks.

## Delivered baseline

The [implemented capability audit](apxtest-capability-audit.md) maps current code to requirements present in delivery history, with retained execution evidence and a fresh local contract check. It distinguishes missing implementation from features already covered by PBI-089's acceptance sections.

The laboratory prototype selects suites from committed file changes, explains selection, executes native utPLSQL tests and retains JUnit results, logs and evidence. It verifies source fingerprints, required inventory, report integrity, tool identity, database correspondence and cleanup through shared CLI and GitHub Action logic. Enforced CI additionally checks authenticated publisher and candidate identity. Relevant uncommitted inputs currently prevent execution; valid evidence can survive unrelated edits, but automatic execution avoidance is not implemented.

[E.21 corrected qualification](../progress/E.21/sprint_E.21_corrections.md), [E.22 closure](../progress/E.22/sprint_E.22_closure.md) and [E.24 qualification](../progress/E.24/requirements-evidence.md) establish the bounded baseline. [BUG-1](../BUGS.md#bug-1--platform-cleanup-failure-can-leave-pr-testing-green) records E.25's platform-cleanup guard. The E.22 tool snapshot is 0.2.1; the E.24/E.25 qualification uses 0.3.0. These experimental snapshots do not establish a general installation or production adoption release. Native coverage gates, HTML coverage and the new module/mode configuration remain planned.

## Native responsibilities and interfaces

| Owner | Responsibility |
| --- | --- |
| Test author | Behavioral requirements, scenarios, expected outcomes and assertions |
| utPLSQL | Discovery, assertions, hooks, execution, coverage measurement and native reports |
| apxTest | File-based test selection, module gate evaluation, effective policy, evidence capture, verification and gate decisions |
| Git | History and committed source identities |
| GitHub Actions | Visible workflow sequencing, conditions, permissions and required checks |
| SQLcl PROJECT | Native export, stage, verify, release, packaging and deployment |

CLI, native PL/SQL access/recording, a callable JavaScript API and the reusable GitHub Action are mandatory interfaces. Expose the qualified utPLSQL version's native capabilities rather than silently restricting users to a fixed reporter or selector. Declare any interface-specific limitations and reject unsupported options explicitly. PBI-094 covers recorded developer-authored `ut.run(...)` calls, PBI-116 covers native utPLSQL-cli options and [PBI-118](../BACKLOG.md#pbi-118-expose-shared-apxtest-capabilities-through-a-javascript-api) covers the public JavaScript API. All reuse shared logic; the existing internal JavaScript exports are not an already qualified public SDK.

Keep the apxTest utility runtime in JavaScript/Node.js without Python or AI. Declare and pin required native clients and frameworks separately; versions, API signatures and packaging belong to qualified design/setup rather than implicit host state.

The reusable JavaScript GitHub Action must invoke the same verifier as the CLI, expose documented inputs/outputs and failure behavior, and be used by the real PR and developer-triggered workflows. Preserve CLI/action decision equivalence as evidence, native options, modules and gates evolve. Missing, stale, altered or incomplete evidence, unauthorized publication, native execution failure and failed platform cleanup must prevent required CI acceptance. GitHub Actions retains workflow sequencing and publication authority.

PBI-094 and PBI-116 remain separate user entry paths with shared evidence handling. Neither permits importing arbitrary old logs as proof of execution. Preserve native option meanings, record effective nonsecret options and relevant scripts/configuration, and report unsupported combinations explicitly. Narrow execution proves only its actual scope.

## Source identity and evidence

Support current working-tree contents, including relevant untracked files, or a named commit, including an older commit. Establish that database definitions match the selected source and use the qualified toolchain required by that source state; preserve current developer work.

Every apxTest test run, local or in CI, must retain its own machine-readable evidence file. Before native execution, write the Git blob ID of every present file in the run’s covered scope, including unchanged dependencies, and record any absent paths. Retain the file with the run outcome even when a test fails or execution is interrupted.

Before executing tests, use Git to identify each relevant file by its native blob object ID in the repository’s object format. Record the path, mode, presence or deletion, and whether the tested snapshot came from the working tree or index. Use Git’s path-aware hashing for working files and the index entries for a staged-only run. When Git filters can change the bytes consumed by the runner, also verify that the tested representation is reproducible before reuse. Check input stability through execution. File object IDs are available before staging or committing. Record the existing base commit separately and associate the eventual candidate commit only after it exists. Associate results with a commit only when its complete relevant contents match. When associating existing local results with a pending commit, compare staged contents with those tested inputs; a mismatch prevents evidence reuse, not every commit. Rerun or defer execution where the configured policy allows, and never associate mismatched results. Adding fingerprints only at commit cannot establish what ran. Preserve original run identity, time, reports and provenance when associating or reusing evidence.

PBI-105 adds a dirty-source execution path to the original PBI-089/093/094 committed-source journeys; it does not remove their committed-source guarantees. Dirty evidence is identified as such until matching committed contents exist. Keep named-candidate execution distinct from a comparison baseline: the existing `--base` option selects a diff baseline and does not select an arbitrary commit to execute.

Evidence must retain run identity and UTC times, immutable baseline/candidate identities where applicable, complete relevant input and runner identities, approved policy, effective nonsecret options, required/discovered/executed inventory, native outcomes/reports and digests, actual tool versions, nonsecret environment identity, independent database/source-match observations and cleanup outcomes. Never derive an expected source-definition baseline solely from the target being checked. Allow portable, redacted evidence to be committed with the change. Exclude generated evidence from the source fingerprints it describes to avoid circular invalidation, verify report integrity separately and preserve failures.

Verified-evidence reuse is mandatory functionality with optional developer invocation. After an apxTest upgrade, reuse older local evidence for the requested scope when the current verifier supports its format and verifies it against current policy, including the identity of the original runner. An upgrade alone does not require rerunning tests. If the format is unsupported or verification fails, explain the specific reason and rerun the affected tests. Explain reuse decisions and support explicit fresh execution. CI must always verify the actual current merge candidate. Under independently approved policy it may satisfy required tests with committed developer evidence after authenticating the original execution, checking report integrity, complete relevant inputs, environment and inventory, and evaluating the current effective gates. A Git commit alone establishes neither execution nor trust. Identify each reused result and its original run, explain any rejection and execute uncovered, invalidated or policy-required fresh suites with their native lifecycle. A verified result below an effective gate is a gate failure.

### Optional database inputs for retesting (under investigation)

Tracked in [PBI-119](../BACKLOG.md#pbi-119-investigate-optional-database-inputs-for-apxtest-retesting).

Investigate allowing a test author to declare database inputs in the test definition alongside the Git file fingerprints that already identify relevant source. Candidates include a database object definition, a grant, selected reference rows and a session setting that affects the test. The proposed behavior is to select the affected test for fresh execution when a declared input changes, even if every relevant Git file is unchanged. If apxTest cannot verify a declared input against the original run, the previous pass is insufficient for reuse.

For example, declare the authorization row read by a test, change that row and check that apxTest selects the test again. Change an unrelated row and check that the same declaration leaves the evidence eligible for reuse when all other checks pass. The investigation should establish which inputs can be observed reliably, how to identify row additions, updates and deletions, and what evidence can be retained without exposing row contents.

## Files modules and commit modes

Project policy belongs in `.asptest/config.yaml`; permanent exclusions belong in `.asptestignore`. These are the requested names for planned interfaces; existing `.testignore` behavior remains the delivered baseline until migration is designed and qualified.

Group source files into named modules to define the scope of module gates. Use reviewed file-to-test mappings to select tests, including all suites mapped to a changed shared file. Report ambiguous and unassigned files, preserve native export layout and bind module membership to the evidence for each gate.

Selection must explain changed files, rule locations, exclusions and deduplicated suites without executing database tests. Include additions, deletions, renames, file modes and unchanged declared dependencies in applicable source/freshness checks. Unknown nonexcluded impact must not silently omit required work. Authoritative policy and inventory come from an independently approved immutable revision; candidate edits cannot authorize narrower requirements.

| Mode | Commit-hook obligation |
| --- | --- |
| Restricted | Every file outside permanent exclusions belongs to one or more tests |
| Relaxed | Configured conditional exclusions are allowed; CI warns with files and reasons |
| Unrestricted | apxTest is disabled at the commit hook |

In either active hook mode, verify evidence offered for association against the actual commit index across the complete relevant scope, including paths, modes, presence and Git object IDs. For a partially staged file, compare with the staged version. A mismatch leaves the evidence ineligible for that commit and allows a rerun or permitted deferral. In unrestricted mode the hook performs no association or verification. CI independently verifies committed evidence in every mode. Permanent exclusions apply in both active modes. Exclusions cannot silently remove required dependencies or override conflicting protection rules. A defined, mapped test may remain pending until pipeline execution; restricted mode requires assignment, not a local pass. Distinguish pending tests, executed tests and excluded files. Unrestricted commit-hook behavior does not disable required CI checks.

### Pre-PR test execution and gate decisions

For a local pre-PR run, compare the branch with the intended target using their merge base. On a shared branch, select proposed changes committed by the current developer by default, using Git committer identity, together with staged changes, unstaged changes and relevant untracked files in the local checkout. Local edits have no Git committer yet. Include them independently of the committer filter. By default prepare and run against the resulting working-tree contents, or select the index snapshot to test exactly what is staged. If a file is partially staged, identify the version actually executed. The developer may include named additional committers or select all committers for a full PR rehearsal. Report the compared revisions, selected identities and attributable changed paths, including additions, modifications, deletions and renames. When contributors touch the same path, retain the selected developer’s applicable change and test the actual candidate contents. The committer filter determines which changes select tests. Each selected test retains its complete required inputs regardless of who committed them. For each path, name its mapped tests or the applicable approved exclusion and reason. Identify every nonexcluded path missing a mapping and return a failing result. Mapped tests deferred to CI remain pending.

The required PR test check applies the same mapping policy to the entire current proposed merge across all committers, even when local hooks were disabled. An uncovered nonexcluded change fails that check even if every selected test passes. The developer can execute the inventory required for the selected scope locally against the intended merge and matching database, using the same approved PR policy and overrides. Report assertion failures and each gate’s scope, threshold, observed value and decision as applicable. Mark unavailable measurements or unknown CI overrides explicitly. Record the selected scope with the evidence. Local and CI decisions must agree for identical scope, inputs and policy. A broader gate remains pending until evidence covers its full scope. Demonstrate a local gate failure, a corrected passing run, and CI acceptance of its committed evidence with zero duplicate native test executions. If the merge or policy changes, CI verifies again and explains any affected work. [PBI-123](../BACKLOG.md#pbi-123-run-pr-tests-and-evaluate-gates-locally-before-opening-a-pr)

### Whole-export test inventory

As a developer, I want to inspect every file in a SQLcl project export so I can see which tests cover it and where current results are missing. List each file with all its mapped tests. For each test, show the recorded outcome when available and distinguish a current result, a stale result and no recorded result. Determine freshness against the inspected source and applicable policy. List excluded files with their matching exclusion rules and flag every nonexcluded file with no mapping, including files untouched by the latest change. [PBI-122](../BACKLOG.md#pbi-122-inspect-test-mappings-and-result-freshness-across-a-complete-sqlcl-export)

## Native results coverage and gates

Verify native test outcomes and configurable native coverage thresholds against declared source scope. Keep native counts, denominators, exclusions, source mappings and measurement limitations. Missing required objects or reports cannot disappear from the decision; unavailable required measurements cannot count as passing.

All required tests must be discovered and accounted for, with no failed, errored, disabled or omitted mandatory tests. A partial selector cannot satisfy a broader suite/module gate. A documentation-only excluded change may report no tests required, never tests passed. Verification rejection returns nonzero with reasons and recovery/rerun guidance. Coverage percentages and file/test assignment do not prove behavioral adequacy.

| Source/object | Applicable verification |
| --- | --- |
| Stored PL/SQL package/type bodies, procedures, functions and PL/SQL triggers | Native test outcomes and supported line/block coverage |
| Tables, constraints and ordinary views | Direct DML/query assertions; executable-code coverage is not applicable |
| APEX definitions, embedded page code, JavaScript and other assets | File/test assignment and relevant behavioral tests; no inferred utPLSQL file coverage percentage |

utPLSQL combines Oracle profiler and block-execution data. Native [coverage documentation](https://www.utplsql.org/utPLSQL/v.3.2.3/userguide/coverage.html) and [reporters](https://www.utplsql.org/utPLSQL/v.3.2.3/userguide/reporters.html) define the available measurements and output formats. Do not invent table coverage, relabel block coverage as complete condition coverage, or equate high coverage with correct assertions. Scenario design stays with authors.

Evaluate each applicable module gate and test gate independently over its declared scope. Acceptance requires every applicable gate to pass, even when the application total meets its target. An approved pipeline override changes only the gate it explicitly targets and may raise or lower that threshold. Evidence must retain effective values, origins and overrides without altering native results. Gate overrides do not waive source identity, report integrity, freshness, authenticity or required candidate validation.

Retain native HTML coverage with working detail navigation as an accessible local/CI artifact alongside the machine-readable reports used for verification. Native execution and report generation remain with utPLSQL. HTML alone does not establish gate acceptance.

## Native delivery and operational requirements

Unit-test focus does not waive PBI-089's existing release qualification: visible SQLcl PROJECT steps must prepare the native artifact and qualify fresh installation, the supported previous-release upgrade, retained data and safe repeat. apxTest supplies native test results and verified evidence; it does not replace delivery orchestration, browser checks, authentication checks or separate concurrency validation. APEXlang selection/freshness compatibility remains bounded by its qualified path; combined Classic/APEXlang delivery is not an implemented capability.

Before SQLcl processing, enforce the source revision's approved release/build and pinned downloads/checksums; an older commit may need an older qualified toolchain. Do not edit project metadata merely to bypass compatibility checks. Use declared GitHub variables/secrets, temporary private job files and cleanup rather than persistent checkout-scratch configuration. Preserve unrelated data and bounded execution/cleanup. Broader clean-host production qualification remains owned by the project SRS and its backlog, not inferred from prepared-host tests.

## Implementation roadmap

Core delivery includes every PBI in steps 1–5 plus all mandatory baseline capabilities above. The listed unfinished items are currently Proposed. Maintain and qualify the GitHub Action alongside every affected step; action integration is not postponed to a final optional phase. This is recommended technical order, not a reassignment of backlog priority or a sprint schedule; design may combine work to share setup and avoid duplicate execution while preserving each criterion.

| Step | Required outcome | Backlog acceptance |
| --- | --- | --- |
| 1 | Authoritative exported source; dirty-worktree and historical-commit testing with accurate evidence association | [093](../BACKLOG.md#pbi-093-test-sqlcl-exported-e5e6-source-through-apxtest-cli-and-pr-workflows), [105](../BACKLOG.md#pbi-105-test-dirty-files-or-named-commits-with-content-bound-evidence) |
| 2 | Validated project policy, permanent exclusions, file-to-test mappings, pre-PR change coverage and file groups for module gates | [106](../BACKLOG.md#pbi-106-configure-apxtest-project-policy), [107](../BACKLOG.md#pbi-107-support-permanent-apxtest-file-exclusions), [113](../BACKLOG.md#pbi-113-define-apex-application-modules-by-source-files), [123](../BACKLOG.md#pbi-123-run-pr-tests-and-evaluate-gates-locally-before-opening-a-pr) |
| 3 | Supported native SQL recording, CLI options, callable JavaScript access and direct database-object tests using shared evidence handling | [094](../BACKLOG.md#pbi-094-record-manual-utplsql-runs-as-verifiable-apxtest-evidence), [116](../BACKLOG.md#pbi-116-pass-native-utplsql-cli-options-through-apxtest), [118](../BACKLOG.md#pbi-118-expose-shared-apxtest-capabilities-through-a-javascript-api), [112](../BACKLOG.md#pbi-112-qualify-direct-database-object-tests-through-apxtest) |
| 4 | Native result/coverage verification, HTML artifacts, pipeline overrides and module gates | [110](../BACKLOG.md#pbi-110-verify-native-utplsql-results-and-configurable-coverage-thresholds), [115](../BACKLOG.md#pbi-115-provide-native-utplsql-html-coverage-reports), [111](../BACKLOG.md#pbi-111-override-test-level-gates-for-a-pipeline-run), [114](../BACKLOG.md#pbi-114-apply-module-level-gates-to-native-utplsql-results-and-coverage) |
| 5 | Local and CI reuse of verified evidence, commit-hook modes and visible deferral to CI | [095](../BACKLOG.md#pbi-095-reuse-verified-apxtest-evidence-before-rerunning-tests), [108](../BACKLOG.md#pbi-108-enforce-restricted-relaxed-and-unrestricted-apxtest-modes), [109](../BACKLOG.md#pbi-109-defer-defined-tests-to-pipeline-execution) |

PBI-094 and PBI-095 are mandatory, including when their implementation shares code with other items. Their statuses and individual acceptance criteria remain unchanged.

Optional authoring enhancement: [PBI-117](../BACKLOG.md#pbi-117-assist-authors-in-generating-native-utplsql-tests-with-an-agent) generates reviewable native tests and synthetic fixtures from source and declared requirements. Authors own assertions and unresolved assumptions. Test execution, coverage and verification must work without AI. Broader test levels remain future scope; existing wider product validation obligations remain in force.

## Proposed native APEX reference analysis

[PBI-121](../BACKLOG.md#pbi-121-analyze-native-apex-references-to-explain-test-impact) separately proposes using native APEX references to identify affected files, then applying reviewed file-to-test mappings to those files. Module grouping and gate evaluation work independently of this analysis. Distinguish component usage from page or component group membership, trace database references to their native source, disclose unresolved references and invalidate affected analysis when its inputs change. [Oracle page groups](https://docs.oracle.com/en/database/oracle/apex/26.2/htmdb/creating-page-groups.html) · [Oracle shared components](https://docs.oracle.com/en/database/oracle/apex/26.2/htmdb/shared-components-page.html) · [Oracle database dependency report](https://docs.oracle.com/en/database/oracle/apex/24.2/htmdb/oracle-apex-app-builder-users-guide.pdf#page=333)

In a qualification application, change only the shared APEX list of values (LOV) named Countries. Explain mode must trace each affected page item to the same LOV through its exported reference and show the reviewed test mapping for each page, as follows.

| Affected page | Item referencing Countries | Mapped native tests |
| --- | --- | --- |
| 10 — Create request | P10_COUNTRY | country_choices |
| 20 — Edit request | P20_COUNTRY | country_choices, edit_request |
| 30 — Search requests | P30_COUNTRY | Missing mapping |

The run must execute `country_choices` once for pages 10 and 20 and `edit_request` once for page 20. The report must still identify page 30 and its missing mapping after both tests pass. Apply the configured policy to the gap. A passing test on another page cannot establish coverage for page 30.

## Delivery checks and adoption

Qualify each PBI against its backlog Test criterion with the coverage/dependency/cost audit required by the test profile. Use actual Oracle and hosted executions where required; synthetic contracts alone cannot prove native behavior or trusted publication. Include controlled failures and corrected passes, relevant-source/option/policy drift, incomplete scope and cleanup failure. Test HTML navigation and native-versus-wrapper option equivalence where applicable. Publish exact source/tool identities and supported limits with usable operating instructions.

Before dependent implementation, settle the configuration schema and migration, overlapping module ownership, supported native options/reporters and JavaScript interface boundary. Record decisions in the assigned design and reconcile changed requirements through the appropriate artifact procedure. A native technology mismatch returns to the Product Owner rather than authorizing a custom substitute.

The real-project pilot passes when a developer outside the apxTest team independently follows the published instructions on their own APEX application, introduces a controlled defect in an exported package, explains why apxTest selects its mapped native test, observes the expected Oracle failure, fixes the package and obtains a fresh authenticated passing test run for the corrected PR candidate. Retain the failing result and the corrected PR run, and record any steps that required help from the apxTest team. [PBI-120](../BACKLOG.md#pbi-120-pilot-apxtest-with-an-outside-developer-on-their-own-application) tracks the proposed pilot. Scheduling and operational ownership remain open.

Keep this contract, affected PBIs and maintained guidance aligned when the Product Owner changes scope. Preserve historical sprint evidence rather than rewriting earlier behavior as if the roadmap were already implemented.
