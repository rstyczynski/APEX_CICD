# E.22 operating reference

Start with the complete [demonstration walkthrough](sprint_E.22_increment_demo.md). [Design](sprint_E.22_design.md) owns selection and reuse decisions, [verification](sprint_E.22_tests.md) owns measured observations, [SRS](../../docs/srs.md) owns wider product requirements, and [test profile](../../docs/test-profile.md#deliberate-validation-design) owns current validation policy.

## Supported tasks and prerequisites

Inspect a validated test manifest without running tests, reject malformed selections before setup, run the disjoint new/existing contract partitions, execute native apxTest and inspect executing-version attribution, then compare retained evidence from0.2.0 and0.2.1. The root suite uses Bash, Python3, Node 24/26, Git and actionlint. The dedicated tool uses Node and its locked npm dependencies. The code command must be on PATH for document viewing.

The native local exercises require the already prepared Oracle 23.26.3/APEX 24.2 host, E21_APP context application and E5_UT3.2.3.4508. The administrator command uses existing local Podman OS authentication and never reads or creates a scratch credential store. Disposable random users and their sessions/mappings are removed after each execution. This is a prepared-host experiment, not a clean-host reproduction claim. Do not direct it at production or retained UAT. Wider environment setup remains in [the laboratory guide](../../docs/deploy.md).

## Selection, final qualification and repetition

The --list option performs read-only whole-manifest validation. An unknown suite, unsafe/missing script, nonexistent function, duplicate entry or empty selected level returns2 before shell sourcing or historical Oracle preparation. Fix the selected manifest and list it again. A successful list proves selection syntax/entry existence, not test success or assertion adequacy.

Use progress/E.22/new_tests.manifest for the new unit/integration checks and component e22_validation for the existing affected smoke/unit/integration regression. That component intentionally partitions assertions already run in A2, while preserving the complete current43-case tool contract union. New integration additionally exercises two actual tool versions and three paired equal-coverage measurements. Existing integration retains the current Oracle selection/bulk/refusal/definition matrix. Hosted native qualification executes visible SQLcl PROJECT fresh/upgrade/repeat stages against the qualified 25.4.1.022.0618 build and retains forty seeded rows. These checks serve different purposes and cannot replace one another.

After source, tool, dependency, mapping, policy, trust or relevant environment changes, rerun affected checks and downstream qualification using fresh evidence directories. No result cache exists. Reuse an unchanged historical record only for its original source/version and stated applicability. Never edit an old report to make it current. If cleanup or source matching fails, preserve the failed run, correct/recover its owned disposable objects, then rerun. The matrix performs its deliberate cleanup-failure recovery and verifies the user is gone.

## Version evidence and upgrades

The CLI reads package.json next to its executing modules and checks package-lock agreement. Each evidence.json contains tools.apxTest and apxTest.version/manifestSha256, together with the existing full runner before/after hashes. APXTEST_ROOT selects candidate data, and APXTEST_VERSION cannot change the executing identity. --version reports the same module version in 0.2.1.

Historical0.2.0 evidence remains0.2.0 after upgrade. Current verification requires the matching runner/version identity and rejects another runner's evidence. Review original version/hash and authenticated publisher where required; a displayed semantic version alone does not establish trusted provenance. Local feedback remains local feedback. The existing enforced action still uses native GitHub/Sigstore verification.

## Evidence navigation and recovery

Use [the screenshot gallery](screenshots/index.html) and [chat archive index](chat/index.html) offline. The [checklist](sprint_E.22_checklist.md) links criteria to actual records. A failed gate does not erase its earlier log. Choose a new output directory if apxTest reports that evidence already exists. Correct uncommitted/scoped source or obtain independent policy approval rather than bypassing those refusals. Complete RUP activation/design/closure only through the specialized adapters.
