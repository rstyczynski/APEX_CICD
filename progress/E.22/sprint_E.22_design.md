# Sprint E.22 design and test specification

Status: Accepted

Self-approved under the Product Owner's explicit YOLO authorization after the [audit](sprint_E.22_regression_audit.md). [Checklist](sprint_E.22_checklist.md) owns completion evidence, [BACKLOG](../../BACKLOG.md#pbi-092-shorten-sprint-validation-while-preserving-required-coverage) acceptance, and [test profile](../../docs/test-profile.md) project validation policy.

## PBI-090: attributable version

Read the executing tool's own package.json through its module-relative path, independent of current directory, APXTEST_ROOT or caller-supplied environment. Add tools.apxTest and a package-manifest SHA-256 to each generated evidence record, alongside the existing before/after runner file hashes. Verify the recorded version and manifest hash agree with the recorded executing package bytes and current verifier. Reject absent/mismatched values for new-format evidence; retain historical evidence unchanged. An upgraded verifier may reject old runner freshness while the historical record remains independently interpretable; acceptance after upgrade is not required by PBI-090.

Use two actual reviewed revisions: 0.2.0 introduces evidence attribution; 0.2.1 adds an operator-facing --version command. Native Oracle/utPLSQL runs with each version produce independent evidence. Do not edit evidence to simulate another version. package-lock root/package version must agree. Candidate-owned metadata and APXTEST_VERSION cannot impersonate the executing version.

## PBI-092: validation and ownership

Keep tests/run.sh as the suite entry point. Add one small read-only manifest preflight that validates the entire selected manifest before any test, fixture bootstrap or shell sourcing. Validate suite/script/function grammar, path containment, actual function existence and duplicates; reject malformed/missing entries and empty selected suites. Add --list to inspect the exact validated selection without executing it. No cache or inferred past success is admitted as current acceptance evidence.

Design explicitly partitions new version/preflight checks from existing checks. Component e22_validation contains existing current apxTest core/definition contracts, runner newline/stdin contracts, private-regression boundary, source parsing and real current apxTest matrix/definition challenges. It excludes unchanged historical domain acceptance and historical hosted receipt readers as explained in the audit. Final new integration covers actual two-version native runs and the measured partition comparison; final regression includes the existing current full Oracle selective/bulk/refusal/cleanup/definition scenarios. The hosted E.22 workflow is also qualified for current native packaged fresh/upgrade/repeat because the shared evidence emitter/verifier changes.

GitHub Actions retains sequencing and conditions. SQLcl PROJECT retains export/stage/verify/release/package/deploy. utPLSQL executes assertions. The manifest helper only checks selection inputs; it neither orchestrates a pipeline nor attests a result. Preserve the canonical submodule exactly.

### Testing Strategy

Test: unit, integration. Unit checks cover attribution invariants, spoof attempts and manifest refusal before shell execution; integration proves real two-version output and comparable executed workloads. New smoke is unnecessary because the existing scoped smoke validates the same executable surfaces.

Regression: smoke, unit, integration; Regression scope: e22_validation. Add affected integration to PLAN before construction: the new executing-tool evidence path affects native output and verification. Smoke checks current Node/Bash/Python/workflow syntax; unit retains all existing current apxTest source/trust/definition contracts and actual runner edge cases; integration retains the full existing current Oracle matrix and independent DDL challenges. This is a deliberate component boundary, not a cheap substitute for affected coverage.

Focused development runs only the changed attribution or manifest tests. Final qualification runs A2 then A3 then B1/B2/B3, with timestamped logs and unchanged executable sources. New checks are not redundantly rerun in B2: the old/new partition's union must equal all tests in the relevant component. A performance experiment separately compares the previous all-new-plus-all-regression pattern with that exact union, reporting setup/test counts and wall times for three paired runs. Both paths use the same code, host and assertions; no synthetic sleep or historical runtime establishes savings.

Reuse: immutable downloads/dependencies may be reused after pin/integrity checks; live Oracle uses fresh random schemas and asserted cleanup every run. Do not reuse candidate test results after source, executable, policy, trust, dependency, mapping or environment changes. Documentation-only changes can retain applicable functional evidence with its exact source identity. Tests remain fresh to each accepted candidate. Relevant changes repeat affected gates and downstream qualification; runner/manifest changes repeat list/preflight and all scoped runner regression; native emitter changes repeat Oracle and packaged qualification. Failed cleanup blocks acceptance; retries retain prior logs. No new historical-fixture setup reuse is implemented without a proven isolation contract.

## Test Specification

UT-V1: executing-module version and manifest digest, independent candidate metadata/current directory/environment; invalid version and package-lock mismatch refusal. UT-V2: missing/forged metadata rejected and original runner hash agreement maintained. These are isolated contracts, not actual Oracle assertions. Target: version.test.cjs and tests/unit/test_apxtest.sh.

UT-T1: entire-manifest preflight catches late injection, unknown suite/missing file/function, duplicates and empty suite before an earlier valid shell entry can mutate a sentinel; --list performs no execution. UT-T2: every registered manifest parses, source and trust guards execute before expensive native work, and local RUP/adapter requirements are present and consistent. Target: tests/unit/test_validation.sh and tests/test_validation.py. Representative source/trust mutations use the real apxTest CLI with no admin command, proving refusal precedes database access, not proving hosted cryptography.

IT-V1: run actual 0.2.0 and 0.2.1 from separate immutable tool revisions on the same committed candidate; assert version, manifest and runner hashes, real native test inventory, cleanup, source stability, preserved old bytes, and distinguishability after upgrade. Target: tests/integration/test_apxtest.sh and tests/version_upgrade.cjs. Oracle/APEX/utPLSQL and the authorized existing prepared host are prerequisites; each run uses isolated disposable users, not retained UAT.

IT-T1: three paired actual baseline/partitioned validation workloads; assert identical unique test identifiers and zero failures, report top-level invocations, actual fixture setup counts and repeated checks removed, paired wall times and limitations. An injected hidden index edit and an unapproved policy/trust input must fail before Oracle setup. Target: tests/integration/test_validation.sh and tests/validation_benchmark.py.

Existing regression: core.test.cjs and definitions.test.cjs (all current inherited assertions); test_runner_final_record, test_private_sql_binding, test_regression_private_boundary; current source smoke; actual definitions-real.cjs and real.cjs. Native E.22 workflow verifies packaged fresh/upgrade/repeat with complete fifteen-test inventory, retained data and cleanup. Source/trust failures must be rejected; no 80% threshold can waive these acceptance outcomes.

Traceability: V1/V2 → UT-V1/V2 and IT-V1; T1/T2/T5/T6 → audit, UT-T2, P8, local policy/adapters; T3 → UT-T1/UT-T2 and timed refusals; T4 → IT-T1 plus identical coverage union and native cleanup; H1–H4 → final documentation/viewport demo, rendered deck/gallery/archive audits and publication receipts.

## Sprint-scoped increments

PBI-090.1 (parent PBI-090): introduce actual executing version attribution in 0.2.0. Acceptance: 43 passing inherited/new contracts and actual 15-test native evidence with version/hash and cleanup. No dependencies.

PBI-090.2 (parent PBI-090): upgrade to 0.2.1, expose --version and demonstrate retained two-version evidence and current native qualification. Depends on 090.1.

PBI-092.1 (parent PBI-092): audit/design and local policy/adapters with verified exact regression selection; acceptance: inventory and executable policy/manifest contracts. No dependencies.

PBI-092.2 (parent PBI-092): whole-manifest refusal, runner compatibility, measured equal-coverage savings and final qualification; acceptance: specified A/B gates, paired measurements and fresh source/trust/cleanup evidence. Depends on 092.1 and tool attribution.
