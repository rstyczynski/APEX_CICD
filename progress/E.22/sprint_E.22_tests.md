# E.22 verification

All selected gates pass at 100%. [Design](sprint_E.22_design.md#testing-strategy) and [PLAN](../../PLAN.md#sprint-e22---validate-efficient-traceable-sprint-testing) own the justified levels/scope. New smoke is not selected. Phase A runs new unit/integration, then Phase B runs existing affected smoke/unit/integration in component e22_validation. No gate failure or flaky exemption is hidden. Initial intended red and the failed documentation rehearsal remain separately retained.

## Required gate outcomes

**A2_unit_early — PASS**, 2.774 seconds. Command: `bash tests/run.sh --unit --new-only progress/E.22/new_tests.manifest`. [Exact log](test_run_A2_unit_early_20261201_231521.log).

**A3_integration — PASS**, 377.263 seconds. Command: `bash tests/run.sh --integration --new-only progress/E.22/new_tests.manifest`. [Exact log](test_run_A3_integration_20261201_231450.log).

**B1_smoke — PASS**, 0.755 seconds. Command: `bash tests/run.sh --smoke --component e22_validation`. [Exact log](test_run_B1_smoke_20261201_232219.log).

**B2_unit — PASS**, 39.113 seconds. Command: `bash tests/run.sh --unit --component e22_validation`. [Exact log](test_run_B2_unit_20261201_232220.log).

**B3_integration — PASS**, 147.912 seconds. Command: `bash tests/run.sh --integration --component e22_validation`. [Exact log](test_run_B3_integration_20261201_232259.log).

A2 contains three version contracts and five manifest/policy test methods. A3 executes two real versions with 30 native assertions, then the three-pair equal 43-case contract comparison. B1 contains two source/runner/workflow smoke entries. B2 contains all 40 existing current-tool contracts plus newline/stdin, private binding and nine private-regression boundary methods, through four runner entries. B3 contains the full current real Oracle matrix and independent DDL challenges, through one runner entry. Negative matrix cases succeed only when the expected refusal/failure/recovery occurs.

## PBI-090 evidence

The actual immutable tools 7413054 (0.2.0) and b9aa266 (0.2.1) run the same committed candidate b9aa266eb008a998a0cbf04a901552136d969368. [Latest upgrade record](tests/upgrade-latest.txt) leads to both original evidence/JUnit/log sets and the comparison receipt. Each version passes six E.5 and nine E.6 tests, verifies with its own code, records correct module-relative identity despite APXTEST_VERSION99.0.0, and preserves the older bytes. Historical0.2.0 [first native execution](tests/version-020/evidence.json) and [43 passing contracts](tests/version-020-contracts.log) remain unchanged. Current source smoke and the [guarded manual rehearsal](tests/manual-rehearsal-corrected.log) also verify --version 0.2.1 and actual 15-test native operation.

Version/hash records identify executing bytes. They do not independently authenticate a publisher. Current verification requires matching tool/runner freshness, and historical evidence is not silently upgraded or accepted for a new candidate.

## PBI-092 evidence and savings

The pre-implementation [audit](sprint_E.22_regression_audit.md) and [155-membership inventory](tests/regression-inventory.json) trace coverage/dependencies/prerequisites/relative costs/overlap. The design reconciles PLAN and retains affected current native coverage. Five actual manifest/policy test methods validate every registry and early refusal/fixture forwarding. [Early boundary receipts](tests/early-boundaries.json) show hidden assume-unchanged source and candidate policy self-approval rejected before administrator startup or evidence creation. Observed times were1.081s and0.120s. The valid comparison path subsequently executes actual native tests, rather than treating refusal alone as correct functionality.

[Benchmark record](tests/benchmark-latest.txt) leads to three actual paired workloads. Repeated aggregate versus disjoint new/existing partitions measured82.618/41.877s,78.442/41.936s and75.017/37.469s. Medians 78.442s and41.877s establish46.6% less wall time. Both workloads cover identical 43 unique test IDs and unchanged source. Baseline executes86 cases; partition 43. Both invoke Node twice at the top level. Separate [actual setup observation](tests/setup-counts.json) counts152 versus 76 fixture directory creations using the same read-only observation wrapper on both paths. This establishes reduced repeated test setup, not an Oracle/framework or hosted setup speedup. All raw setup logs remain retained.

The full historical runner remains available. Unchanged domain engines and immutable old hosted receipt readers are outside this sprint's justified component; no historical requirement is rewritten or waived. P15 and local adapters require a fresh audit each sprint. Reuse rules preserve pinned inputs, fresh affected candidate evidence, isolated/reset environments and cleanup. The canonical submodule diff is empty.

## Real native regression and qualification

The [local native matrix](tests/native-matrix-2026-12-01T23-23-00-104Z/matrix/matrix.json) contains 41 CLI/action observations and complete6/9-suite counts. The [independent local DDL receipt](tests/native-matrix-2026-12-01T23-23-00-104Z/definitions/receipt.json) contains 18 real refusal/restoration challenges. These use actual Oracle/APEX/utPLSQL, fresh random schemas, source/runner stability and cleanup, including controlled failures. They do not establish hosted signature issuance.

Fresh [GitHub native run46767609854](https://github.com/rstyczynski/APEX_CICD_E.22/actions/runs/46767609854) passes on actual source b9aa266 in 14m6s. [Run/jobs](tests/native-run.json), [exact log](tests/hosted-native.log), [artifact assertions](tests/native-verified.json) and [native Git history](tests/native-history-verified.json) establish visible SQLcl PROJECT export/stage/verify/release/package/deploy, qualified 25.4.1.0 build25.4.1.022.0618, pinned archive hashes, fifteen native tests in each fresh/upgrade/repeat phase, twenty independent DDL challenges, forty complete retained rows and cleanup. Native project release commits differ from the input tool candidate and are preserved in the bundle; the exported-source commits are ancestors of their release commits. No artificial equality between those roles is asserted.

Original [native artifacts](tests/hosted-native/native-qualification-46767609854/) include tool output, source baselines, original reports, released archives, retained-data checks, cleanup and native-history.bundle. Hosted Node 24.22.3 uses utPLSQL v3.1.14.4197-develop. Local Node 26.4.0 uses utPLSQL v.3.2.3.4508. Both report Oracle 23.26.3.0.0/APEX 24.2.0 and actual apxTest 0.2.1. The successful hosted UI includes two upstream action deprecation notices; no runtime qualification failure occurred. Upgrading those pinned actions is an unregistered future maintenance direction, not unfinished E.22 acceptance.

## Additional reproduction check

The upgraded helper now clones/detaches the comparison candidate at its immutable revision instead of depending on the tool checkout HEAD. [Fresh affected reproduction](test_run_A3_upgrade_reproduction_20261201_233554.log) passes30 real assertions. The unchanged benchmark, source/trust/runner contracts and native emitter retain their original qualified source identities; documentation-only changes do not require new native inference or deployment.

## Demonstration and limits

[Corrected manual rehearsal receipt](tests/manual-rehearsal-receipt.json) and [original native output](tests/manual-native/evidence.json) establish actual execution of the printed preparation/refusal/acquisition/native commands. The first [failed rehearsal](tests/manual-rehearsal.log) exposed npm --prefix behavior; the working-directory invocation succeeds. [Bugs/recovery](sprint_E.22_bugs.md) separates tooling issues from product behavior. [Gallery](screenshots/index.html) records actual Chrome interactions. Terminal UI access is denied by tool policy; exact CLI logs remain available. No mock terminal screen or inferred Product Owner reaction is presented.

Local rejection contracts are distinct from real Oracle results. This sprint does not claim a new protected PR merge, fresh-host reproduction, production deployment readiness, authentication through an APEX login page or Lifecycle Architecture acceptance.

## Artifacts

[test_run_A2_unit_20261201_231351.log](test_run_A2_unit_20261201_231351.log).

[test_run_A2_unit_early_20261201_231521.log](test_run_A2_unit_early_20261201_231521.log).

[test_run_A3_integration_20261201_231450.log](test_run_A3_integration_20261201_231450.log).

[test_run_B1_smoke_20261201_232219.log](test_run_B1_smoke_20261201_232219.log).

[test_run_B2_unit_20261201_232220.log](test_run_B2_unit_20261201_232220.log).

[test_run_B3_integration_20261201_232259.log](test_run_B3_integration_20261201_232259.log).

[test_run_initial_red.log](test_run_initial_red.log).

[Tool installation](tests/npm-ci.log), [all functional gates](tests/gates.json), [setup counts](tests/setup-counts.json), [native receipts](tests/native-verified.json), [manual rehearsal](tests/manual-rehearsal-corrected.log) and [chat archive](chat/index.html).

[Additional A3 reproduction log](test_run_A3_upgrade_reproduction_20261201_233554.log).

[Later repository-HEAD reproduction](test_run_A3_upgrade_later_head_20261201_234314.log) passes30 real assertions after the dedicated repository advances to its README-only successor380dc1c. The tested comparison candidate remains immutably b9aa266.

Counter clarification: raw benchmark processSetups counts top-level node --test invocations only. Node test workers and child CLI processes are excluded from that counter. Actual fixture-directory observation and case/time measurements are unchanged. Earlier conversation wording is preserved and corrected explicitly rather than rewritten.

## Final offline gallery verification

[Native Chrome verification](tests/gallery-verification.md) passes actual render/navigation, full-resolution/evidence opening, repaired anchor readability and28 final transitions across14 real captures. This closes the user-required H1/H2 boundary; source/native functional tests retain their original qualified candidate. No headless alternative was used.
