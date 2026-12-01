# E.21 implementation

## PBI-089 — current increment

The JavaScript utility, reusable action and real Oracle/GitHub workflows are implemented. Integration/manual selective/bulk and final release/native migration qualification pass; all six final gates pass, with handover and closure recorded separately. Completion is governed by the [requirement checklist](sprint_E.21_checklist.md), not this statement.

The maintained source is [sprint-work/E.21](../../sprint-work/E.21/); its dedicated remote is [APEX_CICD_E.21](https://github.com/rstyczynski/APEX_CICD_E.21). `lib/core.cjs` owns selection/input identities and shared verification. `lib/oracle.cjs` prepares random isolated schemas, discovers native tests, captures reports and cleans fixtures. `lib/prepared.cjs` qualifies actual SQLcl-installed targets. `lib/auth.cjs` adds independent policy checks around native GitHub/Sigstore verification. `bin/apxTest.cjs` exposes run/verify; `action/index.cjs` calls the same verifier. `platform/bind.cjs` binds exact proposed-merge parents before any database preparation. GitHub Actions retains visible sequencing in testing.yml/native.yml/contracts.yml.

Approved dependency scope includes called packages, all fixture DDL/constraints/permissions, APEX application setup, tests/fault injection, helpers, workflow/action code and tool/policy pins. Directory membership detects new/deleted files. Git-ignore syntax is explicit selection policy, including tracked files; conflicting exclusions fail closed. Native discovery adds annotated tests without a JavaScript procedure registry. The reviewed floor is six E.5 and nine E.6 tests, updateable only by independent policy approval.

## Authentication decision

Local evidence is developer feedback. Enforced evidence requires a GitHub artifact attestation, native certificate validation and independent expected repository/workflow/controller/run/candidate identities. The workflow definition blob and controller are externally approved by [trust.json](tests/trust.json). OIDC certificate claims establish publisher identity; workflow-controlled predicates do not. Native `gh attestation verify` owns cryptography and trust-root processing. The earlier Ed25519 secret experiment is retired, its repository signing secret removed; [trust-static-retired.json](tests/trust-static-retired.json) is historical only. An actual cryptographically valid attestation from the unauthorized contracts workflow is rejected by both CLI and action.

## Real execution and preservation

[Hosted ledger](tests/hosted-ledger.json) binds run IDs, exact candidate/base/head identities and downloaded artifacts. Integration PR 3 succeeded at run 46693666349, with six E.5 and nine E.6 tests, zero failures/errors/disabled tests, source match and cleanup. Separate selective PR feedback and manually dispatched runs use the same visible verifier action. Genuine E.5 trimming and E.6 message mutations failed native assertions and required Testing; corrected branches pass fresh native runs. Strict protections apply to develop and main including administrators. After E.5 merged, ordinary E.6 merge was refused until fresh validation of its updated base.

[Real local matrix](tests/regression-e21-matrix/matrix.json) records the current fifteen-test inventory and actual CLI positive/negative scenarios. Earlier `local-matrix` and pilot runs remain historical, including their fourteen-test inventory; they do not establish the final version. Final six-gate results belong in the [test record](sprint_E.21_tests.md).

Native release qualification keeps SQLcl PROJECT export, stage, verify, release, packaging and deployment visible. The same disposable database is explicitly reset between author and fresh-target roles; retained shared targets are untouched. Native fresh/upgrade/repeat checks use packaged migrations, test-only support is installed separately, and twenty retained rows per schema are checked after final tests. The prepared adapter records native source/archive identity and compares production definitions before and after test support cleanup.

## Scope and limitations

Oracle/APEX-context integration is established through declared schema/session identities. Privileged session creation does not prove browser/password authentication. Existing two-session concurrency remains a distinct regression check. No production readiness, Lifecycle Architecture acceptance, universal coverage threshold or automatic PL/SQL dependency inference is claimed. Setup and commands are in the operating manual; the demonstration and handover retain actual receipts and screenshots. Temporary files under .local-apex are disposable and never a configuration authority.

## Resumed correction implementation

See the [correction design and verification record](sprint_E.21_corrections.md). Native Git tree/blob/index reads compare scoped membership, modes and contents directly. Shared verification compares evidence to its recorded commit as well as current relevant inputs. Oracle DBMS_METADATA produces structured logical DDL statements, with native owner remapping, stable statement ordering and generated-name normalization. Outgoing object/column grants participate in identity. Native source-author baselines are frozen before deployment; target manifests read them without deriving expected definitions from targets. Before/after/post-cleanup comparisons remain separate, and pre-test mismatches avoid test-fixture cleanup writes. Corrected reusable native qualification is pinned in the actual PR workflow.
