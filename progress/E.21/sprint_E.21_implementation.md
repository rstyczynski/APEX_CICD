# E.21 implementation record

## Current increment

PBI-089.1 and .2 implement deterministic selection and shared verification in [the source mirror](../../sprint-work/E.21/). The [design](sprint_E.21_design.md) owns choices and the [checklist](sprint_E.21_checklist.md) owns acceptance coverage. PBI-089.3/.4/.5 remain in construction; hosted matrix, native qualification, complete regression and handover are not yet established. The dedicated [repository](https://github.com/rstyczynski/APEX_CICD_E.21) contains sprint work; APEX_CICD retains progress and a source mirror.

## Behavior and boundaries

The JavaScript CLI uses immutable Git baseline/merge-base identities, approved policy from an external immutable revision, Git-ignore syntax, explicit mappings and complete directory-membership/path/mode/content snapshots. It reports dirty relevant source and rejects unmapped impact. Bulk execution selects the complete registered inventory independently of change filtering. Explain queries no database. Developers explicitly commit source; apxTest performs no Git mutation.

Native utPLSQL discovers the actual installed inventory and executes annotated packages. Native JUnit descriptions are matched to native discovery descriptions, while stable package/procedure identities remain in the approved inventory floor. Single-test results cannot satisfy a complete required-suite gate. XML report and execution-log hashes, scope freshness, source matching, cleanup and native outcomes feed the same verifier used by the CLI and reusable Node24 action.

Local reports are developer feedback. Enforced verification additionally requires Ed25519 signatures, an external public-key policy and independently expected repository/workflow/controller/run/candidate identities. Only the trusted publishing job receives the repository signing secret. Candidate SQL executes through the Oracle driver in isolated schemas, without host scripting or signing credentials. GitHub Actions exposes every platform/test/verify/publication stage. Native release workflow separately exposes SQLcl PROJECT export, stage, verify, release, packaging and deployment.

## Verified Oracle behavior so far

The actual [local matrix](tests/local-matrix/matrix.json) at dedicated source 6d66e09 passed E5-only and E6-only explanation/execution, combined native bulk run, irrelevant README reuse, relevant wrapper/called-package/table/test/fault/runner/APEX/tool-input changes, new/deleted scoped files, tampered JUnit, partial single test, both genuine API assertion regressions/corrections and an asynchronous input race. Native reports establish six E5 and eight E6 tests. These observations precede the prepared-native adapter and test-support-file split; later gates must qualify those changes. The initial snapshots under /tmp are supplemental diagnostics rather than final acceptance records.

## User documentation

The CLI help is available from the source checkout after its pinned dependencies are installed:

```bash
node sprint-work/E.21/bin/apxTest.cjs --help
```

This prints run/verify options and required environment inputs. Complete runnable demonstration, native-source commands, hosted receipts and operating instructions are being prepared; do not treat the planned workflow as a successful run. Evidence output must be outside the candidate checkout. A missing approved policy, dirty relevant input, unknown impact, incomplete test inventory or failed cleanup produces nonzero refusal with a rerun instruction.
