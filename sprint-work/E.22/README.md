# apxTest 0.2.1 — Sprint E.22

apxTest selects native utPLSQL suites from committed Oracle source changes and verifies their retained evidence. Git owns source identities, utPLSQL owns discovery/assertions/JUnit, GitHub Actions owns visible workflow sequencing and SQLcl PROJECT owns native export, stage, verification, release, packaging and deployment.

## Executing version evidence

Every executed run retains tools.apxTest plus apxTest.version and manifestSha256, alongside full before/after runner hashes. The tool reads its own module-relative package.json and validates package-lock agreement. Candidate metadata, current directory and APXTEST_VERSION cannot impersonate the executing version. `apxTest --version` prints that version in 0.2.1.

Actual 0.2.0 and0.2.1 executions against the same committed candidate remain distinguishable after upgrade. Old evidence retains its original bytes/version. Current verification requires matching runner/version identity; preserving history does not silently authorize stale evidence for a new candidate. Semantic versions identify behavior, while source hashes and authenticated publisher identity establish their provenance.

## Use the verified walkthrough

Use Node 24/26, Git, the locked npm dependencies and the declared Oracle/APEX/utPLSQL environment. Run npm from this checkout: `npm ci --ignore-scripts`. For prepared-host inputs, exact copyable commands, outcomes, recovery and current evidence, follow the [E.22 complete walkthrough](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.22/sprint_E.22_increment_demo.md) and [operating reference](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.22/user_manual.md). They pin executing code b9aa266eb008a998a0cbf04a901552136d969368. Add its bin directory to PATH or invoke bin/apxTest.cjs with Node.

Set APXTEST_ROOT to committed candidate data and APXTEST_POLICY_COMMIT to an independently approved immutable policy. Configure APXTEST_ADMIN_COMMAND/APXTEST_CONNECT for the authorized environment. Use `apxTest run --all --out` with a fresh external output directory, then `apxTest verify --evidence` with the generated evidence.json path. The walkthrough supplies concrete values and tested output, rather than relying on a nonexistent local develop branch. For selective feedback on a new local change, compare to an existing approved base such as origin/main. Explain performs no database execution and cannot establish installed inventory or assertion adequacy. Native suite/package/test selectors retain their actual partial scope and cannot approve a broader required suite.

Relevant staged, unstaged, untracked, hidden-index or symlink inputs prevent committed-source acceptance. Policy/exclusion changes require independent approval. Scoped dependency freshness includes membership, paths, modes and bytes. Before accepting a changed candidate, rerun affected checks. Native test runs use isolated disposable users and retain source/database matching, complete discovered/executed inventory, original reports, actual tool versions and cleanup outcomes.

## Native and trust boundaries

Local verification is developer feedback. Enforced verification additionally requires independent APXTEST_TRUST/APXTEST_EXPECTED_ORIGIN and delegates cryptographic/OIDC verification to native gh attestation verify. The shared action and CLI use the same verifier. A semantic version, locally passing test or workflow-controlled predicate alone does not establish trusted publisher identity.

E.22 actual [native qualification](https://github.com/rstyczynski/APEX_CICD_E.22/actions/runs/46767609854) passes SQLcl PROJECT fresh installation, upgrade and repeat with fifteen native assertions per phase, twenty definition challenges, forty retained rows and cleanup. The input tool candidate and generated native-project release commits have different roles and are retained separately. The [E.22 verification record](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.22/sprint_E.22_tests.md) distinguishes local contracts, real Oracle observations and hosted native receipts.

The inherited testing/contracts workflow definitions require independently configured controller/trust and intended branch topology before use as protected PR gates. E.22 does not claim a new protected PR merge or fresh E.22 publisher-attestation qualification. The unchanged native trust design and previous real hosted enforcement remain historical [E.21 evidence](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.21/sprint_E.21_tests.md). No signing secret or custom pipeline controller is introduced.

## Deliberate validation

The progress repository's [test profile](https://github.com/rstyczynski/APEX_CICD/blob/main/docs/test-profile.md#deliberate-validation-design), [audit](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.22/sprint_E.22_regression_audit.md) and local RUP P15 govern coverage/dependency/cost selection. E.22 preserves the required 43-case current contract union while removing repeated cases and setup. Three paired workloads measured a 46.6% median wall-time reduction. Both paths invoke the Node test runner twice at the top level. No Oracle or hosted setup speedup follows from that contract benchmark.

Run `npm test` for the whole tool contract set. The progress repository's new/existing partitions and native matrix provide the required sprint qualification. Wider production readiness and Lifecycle Architecture acceptance remain separate decisions.
