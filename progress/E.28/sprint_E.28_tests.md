# E.28 verification

## Scope and gate state

The [design](sprint_E.28_design.md#testing-strategy) partitions the `foundation_partner_pr` component into [new tests](new_tests.manifest) and [existing tests](existing_tests.manifest). Mandatory final order is A2 unit, A3 integration, B2 unit, B3 integration. A1/B1 smoke are not selected in PLAN. No relaxed integration threshold replaces acceptance.

A2 passed one shell test (UT-131), including real-Git selection, dependency-order refusal, receiving branch ancestry and main preservation, wrong source/base/merge/check identity refusal. The implementation then corrected how GitHub associates a check run: the run attaches to the PR head, while its log records the tested temporary merge commit. The fresh A2 repeat passed the revised code. A3 remains pending both actual merged PR records. Development regression checks may run independently for feedback but are not claimed as the ordered B2/B3 gates.

## Functional observations

Forward developer source `83ae48aaca339735f0372ca14b95424ac56d591d`, 2.x main baseline `82b4c07f08d938fb9c82f1ddb188bc8494e83d85`: fresh local Oracle fixture passes COMMON_PASS, LINE_2_PASS, TRANSFER_PASS, E28_COMPLETE, with cleanup. It checks valid objects, ordinary and whitespace formatting, injected rollback atomicity, retained configuration/data, line-specific history/detail and invalid-template rejection. The first collection run missed DBMS_OUTPUT after changing PDB. Re-enabling server output after ALTER SESSION fixed observation and the repeat passed. It did not weaken assertions.

Hosted receiving-fixture run [47925296012](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/actions/runs/47925296012) passed independently using Oracle Free 23.26.3 service against candidate `2b49ed74ba3894aa7b224fe1638673ea589854bf`. PR head is `83ae48a`, and base is `82b4c07`. No merge is claimed. Native workflow_dispatch run [47925749649](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/actions/runs/47925749649) was started for the technology rule's dispatch path; it passed.

The legacy baseline push workflow failed as expected with ORA-20210 whitespace regression before the fix arrived. It is not the receiving PR check and cannot establish the required same-PR blocked merge/recovery. The required-check branch protection and alternative ruleset both return HTTP 403 while the sprint labs are private on the present plan.

## Reproduction

Run from the project root. The test runner sources only the named manifest functions. Unit tests use temporary Git repositories and remove them automatically. Integration validates native PR/check identities before cloning and installing the exact merged SQL in isolated owned Oracle schemas. It requires completed transfers.json, authenticated gh and the named project Oracle container. Expected successful output ends with zero failed tests; missing completion records intentionally prevent acceptance.

```bash
cd "$(git rev-parse --show-toplevel)"
tests/run.sh --unit --new-only progress/E.28/new_tests.manifest
```

The manifest union must equal tests/manifests/component_foundation_partner_pr.manifest and be disjoint before final gates. Actual merges, reverse fixture results, merge refusal/recovery, graphical replay, published mode checks, gallery/archive rendering and slide inspection remain separately tracked in the [requirements checklist](sprint_E.28_requirements_evidence.md).

## Artifacts

- [Red skeleton](tests/skeleton-red.log).
- [A2 first pass](test_run_A2_unit_20261207_213939.log).
- [Forward developer Oracle](tests/forward-developer.log), [executed SQL](tests/forward-developer.sql), [cleanup](tests/forward-developer-cleanup.log).
- [Initial native PR](tests/forward-pr-initial.json), [hosted check](tests/forward-hosted-initial.log).
- [Development unit regression](tests/development-regression-unit.log) and [development integration regression](tests/development-regression-integration.log). These do not replace the required ordered gates.

## Checkpoint verification update

A2 repeat: [timestamped pass](test_run_A2_unit_20261207_214404.log), one shell test, zero failures. [Manifest partition](tests/manifest-partition.json) proves the selections are disjoint and their union equals the approved component. Development unit regression passes four shell tests, and development integration passes two real Oracle checks. The existing regressions emit evidence to historical hard-coded paths; the newly generated run directories alone were moved into [bridge receipt](tests/bridge-regression-run_16379) and [windows receipt](tests/windows-regression-run_16415). Raw logs retain their actual execution-time paths. No prior sprint file was rewritten.

[Dispatch log](tests/forward-dispatch.log) confirms the additional real workflow_dispatch path. [CLI rehearsal](tests/manual-cli-rehearsal.log) executes all four published CLI blocks in order and returns zero. One credential-labeled execution value in each hosted/rehearsal log is explicitly redacted; the native run remains authoritative. Local browser inspection verifies both manual modes, the repaired shared-section switch, gallery thumbnails/previous/next/full-resolution and readable app captures. These checks do not establish the pending reverse or enforced-merge behavior.

## All A2 gate artifacts

- [test_run_A2_unit_20261207_213939.log](test_run_A2_unit_20261207_213939.log).
- [test_run_A2_unit_20261207_214404.log](test_run_A2_unit_20261207_214404.log).
- [test_run_A2_unit_20261207_215235.log](test_run_A2_unit_20261207_215235.log).
- [test_run_A2_unit_20261207_215335.log](test_run_A2_unit_20261207_215335.log).

The last listed A2 run is the current pinned-selection implementation. Earlier A2 passes retain their original code scope.

## Later independent evidence

[Graphical forward receipt](tests/vscode-forward-rehearsal.json) verifies actual Git Graph branch creation, checkout and the single attributed cherry-pick on a local rehearsal branch, preserving actual PR/main state. [Published mode HTTP checks](tests/publication-http.json) return 200 for both URLs, supplementing actual browser observations. [Presentation finalizer](tests/deck-validation-checkpoint-2.json) and [notes inspection](tests/notes-review.json) support the 15-slide checkpoint review. The [local links receipt](tests/local-links.json) records the current checked target/anchor count. These checks do not replace A3 or either receiving merge.


## Continued native refusal and recovery

Both repositories now report public following an external change. Strict receiving-fixture protection, including administrators, is enabled on both mains. [A2 repeated](test_run_A2_unit_20261207_2219.log): one test, zero failures. On the existing forward PR, the deliberately amended rtrim candidate failed independent [Oracle verification](tests/forward-deliberate-failure.log) and hosted run 47932151921 with ORA-20210. The actual [merge request](tests/forward-blocked-merge.log) was refused with HTTP 405: required status check receiving-fixture is failing. Capture 17 records the native disabled Merge state. The [identity record](tests/forward-recovery-identities.json) retains initial, failing and restored heads. The restored candidate’s independent [developer test](tests/forward-recovered-developer.log) passes COMMON_PASS, LINE_2_PASS, TRANSFER_PASS and E28_COMPLETE, with [cleanup](tests/forward-recovered-developer-cleanup.log). Fresh hosted qualification and refreshed receiving review remain required before its merge. [Failing hosted log](tests/forward-deliberate-hosted.log) redacts the transient service credential; it retains actual errors and candidate identity.
