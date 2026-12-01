# apxTest

apxTest selects native utPLSQL suites from committed Oracle source changes and verifies evidence against their complete declared inputs. This Elaboration laboratory uses HELLO_ENTRY_API from E.5 and SECURE_GREETINGS from E.6. Git owns source identities, utPLSQL owns discovery and native JUnit reporting, GitHub Actions owns visible validation and enforcement, and SQLcl PROJECT owns export, stage, project verification, release, packaging and deployment.

## Run and verify

Use Node.js 24 or 26 and install the pinned dependencies with `npm ci --ignore-scripts`. Add this checkout's `bin` directory to PATH. Obtain the approved immutable policy revision and external trust policy from the maintainer. Configure the declared Oracle transport and context application using the complete [operating walkthrough](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.21/sprint_E.21_increment_demo.md). The validated environments are the prepared macOS host and Ubuntu 24.04 GitHub-hosted jobs. Python and AI are unnecessary for this utility.

After those prerequisites, the developer and pipeline commands are identical:

```bash
apxTest run --base origin/develop --explain
apxTest run --base origin/develop --out "$RUNNER_TEMP/selected"
apxTest run --all --out "$RUNNER_TEMP/apxTest"
apxTest verify --evidence "$RUNNER_TEMP/apxTest/evidence.json"
```

A local user supplies an equivalent temporary RUNNER_TEMP directory. Output must remain outside the candidate checkout. A directory containing existing evidence is refused. Relevant staged, unstaged or untracked inputs prevent accepted committed-source evidence. Explain performs no database execution and cannot establish installed inventory or assertion adequacy. Bulk execution uses every required registered suite, independent of changed-file filtering and .testignore.

Native selectors support a complete suite, package or individual test:

```bash
apxTest run --suite E6_TEST:e6.requests
apxTest run --suite E6_TEST.TEST_SECURE_GREETINGS
apxTest run --test E6_TEST.TEST_SECURE_GREETINGS.creates_pair
```

Logical E5_TEST/E6_TEST selectors resolve to isolated native schema identities. Partial execution records its actual scope and cannot satisfy a broader required-suite gate. Native discovery accounts for multiple procedures and packages without a JavaScript procedure registry. The policy's reviewed inventory is an updateable floor, not a universal test-count requirement.

## Policy and evidence

APXTEST_POLICY_COMMIT identifies an independently approved immutable revision. APXTEST_POLICY_REPO can identify its separate trusted Git checkout. Candidate policy and exclusion changes require independent approval. The reviewed scope covers component directories, complete supporting inputs and membership changes. This tool does not infer every static or dynamic PL/SQL dependency. .testignore uses Git ignore syntax, including tracked files, solely for selection. It cannot remove a declared test dependency.

Local verification reports developer feedback. Enforced verification additionally uses `--enforce`, APXTEST_TRUST and APXTEST_EXPECTED_ORIGIN. The shared JavaScript verifier delegates cryptographic and OIDC validation to native `gh attestation verify`, requiring GitHub-hosted execution, the approved workflow's immutable source and certificate-bound run identity. An external allowlist of workflow blob identities permits unchanged approved workflows across later Git commits. Candidate source and controller identities remain explicit. No retained signing secret is used. Sigstore bundles and report hashes travel with the evidence, and GitHub artifacts retain reports for 90 days. Preserve source, reports and bundles independently when longer retention is needed.

The actual workflow explicitly invokes the reusable [verifier action](action/action.yml) with evidence, candidate root, approved policy, external trust, independently expected origin and required-suite inputs. It outputs accepted=true only after all checks pass and fails on rejection. The same CLI/action decisions are exercised through the hosted contracts workflow. A developer can manually dispatch testing.yml with immutable candidate/base resolution and selective/bulk inputs. An optional candidate_pr binds an actual proposed merge and retains mandatory bulk gating. The runner validates native merge parents before database preparation and rechecks head/base before publishing Testing. Integration and release targets require strict current Testing checks. The release PR also calls the pinned native qualification workflow.

The source [manual](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.21/user_manual.md), [requirement checklist](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.21/sprint_E.21_checklist.md) and [verification record](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.21/sprint_E.21_tests.md) describe reproducible setup, real results, failure/recovery cases and limits. Human review still owns assertion adequacy and changes to tests, mappings, exclusions and inventory. This laboratory does not establish broader production readiness or Lifecycle Architecture acceptance.

## Committed inputs and independent native definitions

Scoped worktree and index paths, executable/symlink modes and byte hashes must match the exact Git commit, including hidden assume-unchanged/skip-worktree edits. Verification also checks recorded inputs against their original commit. A later unrelated commit remains reusable.

Native qualification builds a fresh separate reference schema from committed source and freezes its Oracle DBMS_METADATA definitions before target deployment. It also checks the authoring schema against that reference; authoring and deployed targets never define the expectation. Fresh and upgrade baselines are separate immutable files; repeat reuses the upgrade baseline. Target manifests read the baseline and cannot redefine it. Before, after and post-cleanup digests remain separate stability checks. Native SQLcl PROJECT still owns every export, stage, verification, release, packaging and deployment operation.

Supported logical definitions are ordinary tables (including defaults, identity settings, checks, nullability, PK/UK/FK), indexes, nonidentity sequences, PL/SQL packages/bodies/procedures/functions, triggers, views, synonyms and object types/bodies, plus outgoing object/column grants. Oracle extracts DDL; the adapter remaps only the disposable owner and generated constraint names. Storage/tablespace/segment allocation, identity current counters, framework incoming privileges and APEX application configuration are separate environment inputs, not this logical schema digest. The exact harness objects and Liquibase tracking tables are excluded in lib/definitions.cjs. LOB internal objects and identity/constraint implementation indexes are represented by their owning table. Other object types fail explicitly and require qualification before use; no general Oracle schema-equivalence claim is made. Required APEX inputs remain scoped and tested separately.

JavaScript contracts run with npm test. test/definitions-real.cjs challenges constraints, defaults, keys/foreign keys, grants, indexes and triggers without changing package bodies or column names/types. In the native workflow it uses the frozen source baseline and the packaged target. APXTEST_DRIFT_LOCAL=1 uses separate source/target installations for additional Oracle validation. Private connection inputs are ephemeral and removed after execution. Local direct-install challenges are not packaged-release evidence.

Observed Oracle object validity is retained in the metadata record separately. GRANT/REVOKE may invalidate unchanged dependent PL/SQL, so logical identity excludes that transient status. Native compilation and actual utPLSQL execution must still succeed.

The qualified native example disables SQLcl export formatting through the native project configuration to preserve source text identity. It excludes only the exact SQLcl DATABASECHANGELOG bookkeeping tables and DATABASECHANGELOG_ACTIONS_TRG trigger and DATABASECHANGELOG_DETAILS view. Default-formatted packages require separate source-baseline qualification and are conservatively refused if their metadata differs; the utility does not parse or normalize arbitrary SQL semantics.

Scoped source inputs support committed regular and executable Git files (100644/100755). Worktree symbolic links, including dangling links, are detected as membership/mode changes; committed symbolic links (120000) are explicitly refused because Git records the link rather than its target bytes. A directory scope also includes an input at its exact directory boundary, so replacing fixtures/e5/ with a committed directory symlink cannot omit its actual SQL dependencies. SQL fixture installation independently refuses direct SQL-file symlinks. Filesystem lstat errors other than a missing path propagate rather than silently dropping an input.
