# E.21 design

## PBI-089

Status: Accepted (self-approved under explicit YOLO authorization)

### Requirement summary and authority

Deliver all twenty [backlog criteria](../../BACKLOG.md#pbi-089-provide-apxtest-for-single-change-and-bulk-test-verification), traced individually by the [checklist](sprint_E.21_checklist.md). [Setup](sprint_E.21_setup.md) records context; [architecture](../../docs/architecture.md#native-technology-responsibilities) owns technology boundaries. No new universal coverage or production-readiness threshold is added.

### Feasibility and native responsibilities

Node.js performs Git-based scope identity, selection, report checks and cryptographic verification. Native utPLSQL get_suites_info discovers procedures; ut.run and ut_junit_reporter execute/report. The SQL transport invokes a declared SQL client with bounded stdin and captures its actual status. Real Oracle fixtures are isolated and discarded after every run, including failed assertions. SQLcl PROJECT remains responsible for export/stage/verify/release/package/deploy. GitHub Actions exposes preparation, testing, verification, publication and cleanup as separate steps. No custom pipeline controller is introduced.

References: [utPLSQL discovery](https://www.utplsql.org/utPLSQL/latest/userguide/querying_suites.html), [execution](https://www.utplsql.org/utPLSQL/latest/userguide/running-unit-tests.html), [native reporters](https://www.utplsql.org/utPLSQL/latest/userguide/reporters.html), [annotations](https://www.utplsql.org/utPLSQL/latest/userguide/annotations.html), [GitHub PR target event](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target), [Node signatures](https://nodejs.org/api/crypto.html#cryptosignalgorithm-data-key-callback).

### Interfaces and decisions

One CommonJS library supports CLI run/verify and a JavaScript verifier action. Commands retain PBI-089 spelling; logical E5_TEST/E6_TEST selectors resolve to isolated native schemas. Git resolves candidate/base/merge-base identities. Policy comes from an explicitly configured immutable approved revision, including mappings, exclusions, scope and native baseline inventory. Candidate policy changes cannot approve themselves. Evidence identity covers directory membership, file paths, modes and bytes, including unchanged dependencies. Unmapped nonexcluded changes refuse selection. Git ignore syntax is implemented by the pinned ignore library; exclusions conflicting with declared dependency scope refuse selection.

Use native JUnit XML and independently queried discovered inventory. Required suite inventory is compared with native discovery/execution; removal/disabled/zero tests refuses acceptance. New tests are discovered natively and reported without a JavaScript procedure registry. Approved baseline inventory is a review floor, updateable only through independently approved policy. Single-test reports remain partial. Store reports outside the candidate checkout.

Use Ed25519 signatures from a separate trusted Actions publishing job; its private key is a repository secret available only after successful candidate execution. Verification trusts an external public-key policy and expected repository/workflow/run/candidate information rather than manifest assertions. Candidate SQL runs in a database container with restricted fixture schemas and no signing credentials. Trusted runner/workflow/CLI are checked out from the approved immutable controller revision, separate from candidate source data. Developer local evidence is explicitly feedback and cannot satisfy enforced authentication. Fresh integrated and release candidates require bulk evidence and strict required checks with up-to-date branches.

Supported lab target: Node 22/24/26 (action runtime Node24), Oracle Free 23, APEX 24.2, utPLSQL 3.1.14 at pinned existing commit 072dfbc1d0ed37f8da9c0ff87823906483ea3887, SQLcl metadata 25.4.1.0/build 25.4.1.022.0618 for current native states. Record actual observed versions; historical regression retains its separately qualified SQLcl 25.3 state. Pin downloaded tool hashes from E.19 qualification.

### Sprint children

PBI-089.1 delivers deterministic Git selection and complete input identity (AC 1–9). PBI-089.2 delivers shared evidence verification/authentication (AC 11–15,19), depending on .1. PBI-089.3 delivers isolated native E.5/E.6 execution and negative/recovery checks (AC 6,10–12,18,20), depending on .1/.2. PBI-089.4 delivers real PR/manual/release workflows, enforced checks and native qualification (AC 14,16–20), depending on .1–.3. PBI-089.5 delivers six gates, gallery, transcript, reproducible walkthrough, presentation, audit and closure, depending on all previous children. Each child completes only with its corresponding actual evidence; these are sprint refinements, not new root backlog scope.

### Testing Strategy

Test: smoke, unit, integration. Regression: smoke, unit, integration; full unfiltered suite. Smoke checks CLI/action syntax, declared runtime/dependencies and workflow boundary. Unit tests use disposable Git repositories and synthetic reports to prove selection, identity and equivalent CLI/action refusal behavior; they cannot establish Oracle behavior. Integration executes real CLI Oracle runs, mutations, cleanup/freshness negatives and reads actual hosted candidate receipts. Existing historical tests run with preserved pre-run evidence restored byte-for-byte; new outputs remain under E.21.

## Test Specification

SM-1: tests/smoke/test_apxtest.sh:test_apxtest_source checks JavaScript syntax, CLI help and native/action workflow declarations; missing utility fails before implementation.

UT-1: tests/unit/test_apxtest.sh:test_apxtest_contract invokes Node native tests against isolated Git fixtures: baseline/change kinds, dirty/untracked/deleted/renamed dependencies, Git-ignore semantics/conflicts, deduplication/unmapped refusal, policy immutability, complete snapshot freshness including new files, report tampering, missing/disabled tests, partial inventory, cleanup/source mismatch and unauthorized publisher; CLI/action decisions must agree. Synthetic sources are labeled.

IT-1: tests/integration/test_apxtest.sh:test_apxtest_real checks actual E.5-only/E.6-only/bulk CLI runs, JUnit inventory and assertions, both mutation failures/recovery, relevant/irrelevant source changes, cleanup and current hosted PR/manual/release receipts. Required infrastructure: prepared Oracle/APEX/utPLSQL and fresh GitHub-hosted jobs. No synthetic receipt accepted.

All tests trace to PBI-089 and its checklist; six timestamped gates are mandatory. Initial red skeleton execution precedes implementation. Runtime timing is measured, not an acceptance threshold.
