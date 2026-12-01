# E.21 design

## PBI-089

Status: Accepted (self-approved under explicit YOLO authorization)

### Requirement summary and authority

Deliver all twenty [backlog criteria](../../BACKLOG.md#pbi-089-provide-apxtest-for-single-change-and-bulk-test-verification), traced individually by the [checklist](sprint_E.21_checklist.md). [Setup](sprint_E.21_setup.md) records context; [architecture](../../docs/architecture.md#native-technology-responsibilities) owns technology boundaries. No new universal coverage or production-readiness threshold is added.

### Feasibility and native responsibilities

Node.js performs Git-based scope identity, selection, report checks and cryptographic verification. Native utPLSQL get_suites_info discovers procedures; ut.run and ut_junit_reporter execute/report. The SQL transport invokes a declared SQL client with bounded stdin and captures its actual status. Real Oracle fixtures are isolated and discarded after every run, including failed assertions. SQLcl PROJECT remains responsible for export/stage/verify/release/package/deploy. GitHub Actions exposes preparation, testing, verification, publication and cleanup as separate steps. No custom pipeline controller is introduced.

References: [utPLSQL discovery](https://www.utplsql.org/utPLSQL/latest/userguide/querying_suites.html), [execution](https://www.utplsql.org/utPLSQL/latest/userguide/running-unit-tests.html), [native reporters](https://www.utplsql.org/utPLSQL/latest/userguide/reporters.html), [annotations](https://www.utplsql.org/utPLSQL/latest/userguide/annotations.html), [GitHub PR target event](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target), [GitHub artifact attestation verification](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations/verifying-the-provenance-of-binaries).

### Interfaces and decisions

One CommonJS library supports CLI run/verify and a JavaScript verifier action. Commands retain PBI-089 spelling; logical E5_TEST/E6_TEST selectors resolve to isolated native schemas. Git resolves candidate/base/merge-base identities. Policy comes from an explicitly configured immutable approved revision, including mappings, exclusions, scope and native baseline inventory. Candidate policy changes cannot approve themselves. Evidence identity covers directory membership, file paths, modes and bytes, including unchanged dependencies. Unmapped nonexcluded changes refuse selection. Git ignore syntax is implemented by the pinned ignore library; exclusions conflicting with declared dependency scope refuse selection.

Use native JUnit XML and independently queried discovered inventory. Required suite inventory is compared with native discovery/execution; removal/disabled/zero tests refuses acceptance. New tests are discovered natively and reported without a JavaScript procedure registry. Approved baseline inventory is a review floor, updateable only through independently approved policy. Single-test reports remain partial. Store reports outside the candidate checkout.

Use GitHub artifact attestations from the separate trusted Actions publishing job. GitHub/Sigstore validates OIDC certificates, signatures and transparency data; the narrow JavaScript adapter additionally checks the independently approved repository, workflow definition blob, immutable controller, certificate run identity and candidate. The workflow-controlled predicate is never an identity root. No private signing key remains in the repository secrets. The initial static-key experiment is retired because candidate-controlled workflow access would make that secret an unsuitable identity root. Verification invokes native `gh attestation verify` and fails closed if its trust roots or bundle are unavailable. Candidate SQL executes in disposable database schemas before the separate publisher runs; trusted controller code is checked out independently from candidate data. Local evidence remains developer feedback. Strict branch protection requires current Testing checks, including administrators. `bind.cjs` validates the proposed merge's exact base/head parents before database preparation; this corrects an observed stale GitHub merge-ref race.

Supported utility runtimes are Node.js 24 and 26; actual runs used 24.22.3 hosted and 26.4.0 locally. Oracle Free 23.26.3.0.0 and APEX 24.2.0 were observed. Hosted utPLSQL is pinned to commit 072dfbc1d0ed37f8da9c0ff87823906483ea3887 (actual v3.1.14.4197-develop); the prepared local E5_UT installation reports v3.2.3.4508. Both exact values are declared in approved policy. SQLcl metadata 25.4.1.0 and qualified build 25.4.1.022.0618 are mandatory for current native project states. Download checksum is pinned in the native workflow. Historical regression selects its separately qualified 25.3 state. Versions are measured in evidence, never inferred from an executable name.

The approved native baseline inventory is six E.5 tests across two packages and nine E.6 tests across two packages. This is a review floor for this policy revision, not a universal or permanent count. New annotated procedures are discovered by utPLSQL. Reducing the floor requires independent policy approval. Full runs use the candidate as their internal selection baseline because changed-file filtering is bypassed; the actual PR base/head remain independently bound in the merge commit parents and hosted run ledger.

### Security and evidence decisions

The approved controller is 060787f9435086d56f0fddafba10aca58d486a81. The external trust record is [tests/trust.json](tests/trust.json). Native certificate validation and shared verifier run in actual workflows. The equivalence workflow signs the unauthorized case with a cryptographically valid certificate from a different workflow: rejection therefore exercises publisher identity, rather than only corrupt JSON. Repository and policy administration remain a human review responsibility; provenance does not establish assertion adequacy. GitHub stores immutable run/artifact records, and the sprint repository retains downloaded native reports, manifests, bundles and verification receipts for durable audit.

### Sprint children

PBI-089.1 delivers deterministic Git selection and complete input identity (AC 1–9). PBI-089.2 delivers shared evidence verification/authentication (AC 11–15,19), depending on .1. PBI-089.3 delivers isolated native E.5/E.6 execution and negative/recovery checks (AC 6,10–12,18,20), depending on .1/.2. PBI-089.4 delivers real PR/manual/release workflows, enforced checks and native qualification (AC 14,16–20), depending on .1–.3. PBI-089.5 delivers six gates, gallery, transcript, reproducible walkthrough, presentation, audit and closure, depending on all previous children. Each child completes only with its corresponding actual evidence; these are sprint refinements, not new root backlog scope.

### Testing Strategy

Test: smoke, unit, integration. Regression: smoke, unit, integration; full unfiltered suite. Smoke checks CLI/action syntax, declared runtime/dependencies and workflow boundary. Unit tests use disposable Git repositories and synthetic reports to prove selection, identity and equivalent CLI/action refusal behavior; they cannot establish Oracle behavior. Integration executes real CLI Oracle runs, mutations, cleanup/freshness negatives and reads actual hosted candidate receipts. Existing historical tests run with preserved pre-run evidence restored byte-for-byte; new outputs remain under E.21.

## Test Specification

SM-1: tests/smoke/test_apxtest.sh:test_apxtest_source checks JavaScript syntax, CLI help and native/action workflow declarations; missing utility fails before implementation.

UT-1: tests/unit/test_apxtest.sh:test_apxtest_contract invokes Node native tests against isolated Git fixtures: baseline/change kinds, dirty/untracked/deleted/renamed dependencies, Git-ignore semantics/conflicts, deduplication/unmapped refusal, policy immutability, complete snapshot freshness including new files, report tampering, missing/disabled tests, partial inventory, cleanup/source mismatch and unauthorized publisher; CLI/action decisions must agree. Synthetic sources are labeled.

IT-1: tests/integration/test_apxtest.sh:test_apxtest_real checks actual E.5-only/E.6-only/bulk CLI runs, JUnit inventory and assertions, both mutation failures/recovery, relevant/irrelevant source changes, cleanup and current hosted PR/manual/release receipts. Required infrastructure: prepared Oracle/APEX/utPLSQL and fresh GitHub-hosted jobs. No synthetic receipt accepted.

All tests trace to PBI-089 and its checklist; six timestamped gates are mandatory. Initial red skeleton execution precedes implementation. Runtime timing is measured, not an acceptance threshold.

## Resumed correction scope

The [resumed correction record](sprint_E.21_corrections.md) supersedes previous completion claims for committed-input and independent database-definition checks. Earlier receipts remain version-scoped; renewed verification and closure are pending.
