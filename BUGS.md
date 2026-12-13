# Bug register

Defects found after sprint closure are registered here under [local RUP policy P16](RUP_patch.md#p16-register-defects-discovered-after-sprint-closure). Each entry links to its sprint and evidence.

## BUG-1 — Platform cleanup failure can leave PR Testing green

- **Originating sprint** [E.24](PLAN.md#sprint-e24---qualify-native-apexlang-processing-and-test-evidence)
- **Fix sprint** [E.25](PLAN.md#sprint-e25---replay-apexlang-stories-and-qualify-mixed-format-staging)
- **Item** PBI-101, E.24 verifier workflow
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-02, post-closure review

- **Symptom.** The PR can show `Testing: success` if database or temporary SQLcl connection-file cleanup fails after a passing `apxTest` report is uploaded. Source inspection established this path. The recorded green run completed platform cleanup successfully. [Green run](https://github.com/rstyczynski/APEX_CICD_E.24-verifier/actions/runs/46956295774) · [Cleanup receipt](progress/E.24/tests/hosted-green/native-e24-46956295774/platform-cleanup.txt)
- **Root cause.** The Oracle job uploads the report before platform cleanup. The downstream Testing job runs regardless of the Oracle job's result and can publish success based on the authenticated report alone. The report's cleanup field covers work inside `apxTest`. [Artifact upload and platform cleanup](https://github.com/rstyczynski/APEX_CICD_E.24-verifier/blob/a0299d6e825ae7ffb81b408cad1e501eb7663064/.github/workflows/testing.yml#L298-L325) · [PR status publication](https://github.com/rstyczynski/APEX_CICD_E.24-verifier/blob/a0299d6e825ae7ffb81b408cad1e501eb7663064/.github/workflows/testing.yml#L396-L420)
- **Fix.** E.25 controller `5ec1dc60f830630f73bf911a3abd1d0506647fd5` preserves raw/authenticated reports and adds a visible native workflow condition requiring `needs.oracle.result == success` before publishing `Testing: success`. A dispatch-only fault after actual cleanup validates failure propagation without retaining private material. [E.25 workflow](https://github.com/rstyczynski/APEX_CICD_E.25-verifier/blob/5ec1dc60f830630f73bf911a3abd1d0506647fd5/.github/workflows/testing.yml) · [Test record](progress/E.25/sprint_E.25_tests.md#bug-1-actual-hosted-fault)
- **Verification.** [Fault run 46970171898](https://github.com/rstyczynski/APEX_CICD_E.25-verifier/actions/runs/46970171898) passes all sixteen real Oracle cases and native authenticated report verification, retains raw/authenticated/native artifacts, then fails the platform cleanup step and downstream result guard, publishing `Testing: failure`; ordinary protected merge is refused. [Fresh clean run 46972369559](https://github.com/rstyczynski/APEX_CICD_E.25-verifier/actions/runs/46972369559) repeats complete native setup/tests, removes private files/database successfully and publishes `Testing: success`. [Failure state](progress/E.25/tests/hosted-cleanup-failure-state.json), [clean state](progress/E.25/tests/hosted-cleanup-success-state.json), [failure PR status](progress/E.25/tests/cleanup-failure-pr-status.json), [clean PR status](progress/E.25/tests/cleanup-success-pr-status.json), [protected merge refusal](progress/E.25/tests/cleanup-failure-merge-refused.log).

## BUG-72 — E.30 hosted VS Code operations lack real screenshots

- **Affected sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, published branch and release preparation guide
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, FR-14 walkthrough audit

- **Symptom.** The preparation guide describes hosted VS Code operations without adjacent captures, including inspecting a partner conflict in Merge Editor, publishing the receiving branch, selecting the receiver and develop base in GitHub Pull Requests, and inspecting the actual tagged promotion. The synthetic local setup, feature changes, promotions and cleanup have their own captures. [Partner transfer instructions](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=vscode#partner) · [Tagged release instructions](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=vscode#deployment)
- **Cause.** The published guide precedes E.30 execution. On 2026-12-08 both designated remotes advertised only main and no release tags. The synthetic rehearsal supplies only local Git history. [E.30 plan](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Fix and verification.** The completed E.30 execution guide replaces the unillustrated extension/picker/merge-editor preparation steps with actual built-in VS Code terminal operations and adjacent isolated Dark Modern captures. It requires no exercise extension and directly links the permitted illustrated empty-profile setup. Actual hosted PRs, both transfer directions, selected attribution/order, patch/minor tags/checks, ancestry and cleanup are shown and independently verified. [Current coverage](progress/E.30/tests/fr14-walkthrough-coverage.json) · [Publication](progress/E.30/sprint_E.30_manual_publication.md).

## BUG-75 — E.30 preparation guide only partly introduces the branching workflow

- **Affected sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, branch and release preparation guide
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-08, documentation audit of the published preparation guide

- **Symptom.** The opening branching model shows the example revisions and how released history starts the next development increment. It leaves the reader without an explanation of the feature branch's role and why changes move through separate reviewed PRs into `develop`, `release` and `main`. [Published branching model](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=vscode#model)
- **Root cause.** The model text follows the diagram's revision labels. The feature work, partner receiving PRs and promotion steps are explained later in the rehearsal. [Local preparation guide](progress/E.30/sprint_E.30_user_manual.html#model)
- **Fix and verification.** The completed manual opens before setup with branch roles, receiving checks and candidate correction, selected prerequisites, distinct tag/package/API versions and released-history return. Both local/live modes pass their introduction and exact-resource review. [Current introduction](progress/E.30/sprint_E.30_user_manual.html#understand-the-git-and-github-features-in-this-lesson) · [Publication](progress/E.30/sprint_E.30_manual_publication.md).

## BUG-69 — Concurrent greeting writers can associate another session’s row

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** Source inspection found that the legacy, bridge and Foundation writers select the table-wide maximum greeting ID after insert. A concurrent commit can change the selected row. The original finite replay passed. [Legacy writer](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/sprint-work/E.29/legacy-baseline.sql#L30) · [Bridge writer](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/sprint-work/E.29/bridge.sql#L25) · [Foundation writer](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/sprint-work/E.29/foundation-v2.sql#L41)
- **Fix.** Return the generated greeting ID directly from the insert. The E.29 bridge and Foundation writers use that ID, and the APEX-facing function retains its text-only return. [Runtime package](sprint-work/E.29/greeting-runtime.sql)
- **Verification.** The original bridge associated a request with an unrelated higher ID. The corrected writer paths passed, including the two-session lock and retry test. SQLcl PROJECT froze seven additive successor releases for the E.29 and E.30 replay routes. Fresh deployment verified the exact E.29 and E.30 browser greetings, both migration windows and interruptions, and the zero-changeset repeat with history and configuration preserved. [Oracle verification](progress/E.29/sprint_E.29_tests.md#bug-69-greeting-identity-verification) · [Native release receipts](progress/E.29/tests/bug69-release-verification.json)

## Sprint bug logs

[E.1](progress/E.1/sprint_E.1_bugs.md) · [E.3](progress/E.3/sprint_E.3_bugs.md) · [E.6](progress/E.6/sprint_E.6_bugs.md) · [E.12](progress/E.12/sprint_E.12_bugs.md) · [E.13](progress/E.13/sprint_E.13_bugs.md) · [E.14](progress/E.14/sprint_E.14_bugs.md) · [E.15](progress/E.15/sprint_E.15_bugs.md) · [E.16](progress/E.16/sprint_E.16_bugs.md) · [E.17](progress/E.17/sprint_E.17_bugs.md) · [E.18](progress/E.18/sprint_E.18_bugs.md) · [E.19](progress/E.19/sprint_E.19_bugs.md) · [E.20](progress/E.20/sprint_E.20_bugs.md) · [E.21](progress/E.21/sprint_E.21_bugs.md) · [E.22](progress/E.22/sprint_E.22_bugs.md) · [E.24](progress/E.24/sprint_E.24_bugs.md)


## BUG-91 — E.30 native staging can omit uncommitted exports

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, local authoring tutorial
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, actual local Podman replay

- **Symptom.** Export, stage, verify, release and packaging returned success, but the generated ZIP lacked the new formatter/limit SQL. Actual archive-content assertions failed.
- **Root cause.** The appendix omitted committing exported source before PROJECT staged Git changes. The first new function remained untracked.
- **Fix.** Add explicit source review/add/commit before both stage invocations, prepare committed source baselines in the author provisioner and document the runnable local replay.
- **Verification.** Repeated both sequences from a freshly provisioned author. The 1.2.1 ZIP now contains its changed formatter and the 1.3.0 ZIP contains the formatter and prerequisite; native verify passed. [Replay evidence](progress/E.30/tests/post-closure-replay-2026-12-08.md).

## BUG-96 — E.30 native setup leaves out E.29 inputs in a sparse progress checkout

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, fresh native replay
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** The sparse-checkout expansion selects only the E.30 helpers and SQL. The fresh author and target provisioners require `sprint-work/E.29`, and the migration steps read `progress/E.29/tests`. The setup also requires an existing role file before a learner can reach the fresh-target preparation.
- **Fix and verification.** The setup now acquires and checks both sprints’ required inputs before provisioning. The exact setup block passed in fresh cone and non-cone sparse checkouts with no role file selected. [Replay evidence](progress/E.30/tests/post-closure-replay-2026-12-08.md)

## BUG-97 — E.30 fresh patch and minor replay omits the native minor deployment command

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, native patch and minor walkthrough
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** The patch snapshot follows patch deployment in the command sequence, and the minor SQL is invoked without a corresponding copyable deployment command. Historical authoring and fresh deployment instructions are interleaved.
- **Fix and verification.** Reordered the fresh route and added the verified minor deployment command. On fresh app 830001 the pre-deployment check failed with ORA-06550. After the deployment, the 80/81 boundary, exact browser greeting and configuration preservation checks passed. [Replay evidence](progress/E.30/tests/post-closure-replay-2026-12-08.md)

## BUG-98 — E.30 migration commands can complete without traffic overlapping cutover

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, E.29 migration regression
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** Traffic commands block the walkthrough shell. Executing the published blocks sequentially starts deployment after the traffic stream exits. Successful writes alone do not prove availability during either native cutover.
- **Fix and verification.** Grouped the traffic and native deploy commands and joined the two processes before continuing. Each Hello and World live stream showed 3 maintenance and 37 recovered samples, and the final preservation and zero-changeset repeat passed. [Replay evidence](progress/E.30/tests/post-closure-replay-2026-12-08.md)

## BUG-99 — E.30 cleanup targets both profiles even when only one was provisioned

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, tutorial cleanup
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** The copyable block invokes both destructive profiles, while provisioning asks learners to select only one. The next block deletes any currently selected role path. Clone removal then accepts any Git checkout with a matching scratch subdirectory.
- **Fix and verification.** The cleanup now chooses the profile matching this run’s exact role file and requires the scratch ownership marker before deleting clones. The guard refused an unrelated input. Both actual target cleanups passed and an independent Oracle inventory confirmed removal. [Replay evidence](progress/E.30/tests/post-closure-replay-2026-12-08.md)

## BUG-100 — E.30 replay does not account for the prepared Oracle Free capacity limit

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, fresh native replay
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** The fresh patch import failed partway through APEX page metadata with ORA-12954, the Oracle Free 12 GB limit. It occurred with three disposable replay targets provisioned on the same lab. The guide omitted capacity recovery.
- **Fix and verification.** Documented sequential targets and ORA-12954 recovery. Retrying the same verified patch after releasing the other task-owned targets succeeded. The minor and separate migration completed on the same host, with cleanup between routes. [Replay evidence](progress/E.30/tests/post-closure-replay-2026-12-08.md)

## BUG-101 — E.30 transfer inspection omits the complete receiving diffs

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, partner transfers
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** The transfer commands list the reverse commits and current SQL filenames. They never display the full receiving diff in either direction, so the learner cannot verify actual file changes as in E.27 and E.28.
- **Fix and verification.** Added full receiving diffs for both directions. Verified the PR scopes against Git merge trees, replayed both ordered selections locally, and confirmed the unrelated diagnostic was absent. [Replay evidence](progress/E.30/tests/post-closure-replay-2026-12-08.md)

## BUG-102 — E.30 receiving fixture leaves copied SQL in the Oracle container

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, Oracle receiving fixture
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** The fixture removes its database schema, while the uniquely named container directory holding staged SQL is left behind on pass and failure.
- **Fix and verification.** The fixture now removes its allocated container scratch directory on exit. The historical failing feature and both passing receivers left the scratch inventory unchanged. [Replay evidence](progress/E.30/tests/post-closure-replay-2026-12-08.md)

## BUG-103 — E.30 receiving walkthrough pauses in the integrated terminal pager

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, VS Code review and transfer walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, VS Code replay on PA27JCV
- **Symptom and cause.** The receiving history stopped at the pager prompt in a clean VS Code integrated terminal. Its remaining attribution lines and the two receiving diffs stayed pending until the pager closed. The earlier redirected CLI replay did not use an interactive pager.
- **Fix and verification.** Set Git and GitHub CLI pager output to `cat` in the dedicated review shell. A second fresh clone in VS Code completed both receiving diffs and all checked release and ancestry blocks without pager input. [Desktop replay evidence](progress/E.30/tests/vscode-replay-2026-12-09.md)

## BUG-104 — E.30 VS Code walkthrough omits the switch to its native operations terminal

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, VS Code handoff to native maintainer operations
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, VS Code walkthrough audit
- **Symptom and cause.** The VS Code setup opens one terminal in the exercise folder and then enters the primary companion clone. Only CLI mode explains that native commands start in a different terminal and repository. Running native repository discovery from the terminal that VS Code mode has prepared selects the companion clone.
- **Fix and verification.** Added the second-terminal profile, rename and checkout-origin instructions to VS Code mode. The live integrated terminal refused the companion origin before native setup and accepted the prepared progress checkout. [Desktop replay evidence](progress/E.30/tests/vscode-replay-2026-12-09.md)

## BUG-105 — E.29 and E.30 assume a preprovisioned learner desktop

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) and [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-129, PBI-130 and shared Foundation prerequisites
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, post-closure Product Owner review
- **Symptom and cause.** The installed lab was an implicit prerequisite. A new desktop has no running Podman machine, Oracle/APEX/ORDS, `E1_DEV_C` workspace, ordinary browser account or pinned native client. The target provisioner only creates an exercise schema inside an existing lab. The historical infrastructure path also defaults to a persistent credential file under checkout scratch.
- **Fix.** The shared prerequisites require Podman for every tutorial and give learners the pinned lab bootstrap, account setup and credential locations. E.29, E.30 and the E.30 authoring companion link there and run the shared read-only check before exercise provisioning. [Prerequisites](docs/training/prerequisites.html#apex-lab-setup) · [Quality guide](docs/tutorial-quality-guide.md#design-the-learners-starting-state)
- **Verification, 2026-12-09.** The shared check passed on the local Podman lab with SQLcl 25.4.1.0 build 25.4.1.022.0618. Cached APEX, Java and SQLcl archives matched their pinned checksums. The installer rejected the occupied lab and an in-checkout credential path, and the readiness check rejected a missing tool cache. The workspace SQL created a disposable workspace and unlocked ordinary account in Oracle, refused a duplicate, and the audit removed its workspace and schema. The E.29 migration and browser profiles and E.30 patch and migration profiles each created a disposable schema and mode-0600 role input, connected with the pinned SQLcl and passed cleanup. Both rebuilt HTML manuals passed their static checks. Local browser replay in CLI and VS Code modes verified the prerequisite link, readiness command before provisioning, and version footer.
- **Fresh-VM startup finding.** On an Apple M4 Pro running macOS 26.7.3, the first boot of the newly initialized Podman 6.0.0 VM exited with krunkit 1.1.1 status 2. The retained VM was restored and its preflight inventory matched. The prerequisite page now documents how to build and use the checksum-pinned krunkit 1.3.2 helper with the standalone Apple Command Line Tools.
- **Fresh VM acceptance, 2026-12-09.** A new 4 CPU, 6 GiB RAM, 30 GiB Podman VM started empty after the documented helper recovery. Fresh APEX, Java and SQLcl downloads and both pinned container images passed verification. Oracle Free, APEX 24.2 and ORDS 25.3 installed before the bootstrap created the workspace, private platform credentials and an ordinary browser account. SQLcl 25.4.1.0 build 25.4.1.022.0618 deployed the verified legacy ZIP in a fresh E29_VISUAL schema with 36 changesets. Oracle verified app 829004, the three 1.1.0 components, the original control and the single seed row. Chrome signed in with the newly entered password and displayed the authenticated Home as lab_user with Create greeting. The optional browser navigation to Greeting history timed out, so the seed row was verified through Oracle. The original VM was restored and its running containers, container IDs, named volumes, database identity, APEX application inventory and global Podman connections matched the preflight. This was an empty Podman VM on the existing Apple Silicon Mac with the standalone Command Line Tools selected for the rehearsal.

## BUG-106 — E.29 introduction exposes design and acceptance records

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, Foundation page transfer and migration tutorial
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the published CLI tutorial
- **Symptom and cause.** The opening paragraph includes links to the backlog, sprint plan, design, tests and requirements evidence because delivery records were included in the learner introduction.
- **Fix and verification.** Replaced the opening with the learner’s task and verified the introduction in both rendered modes. [Verification](progress/E.29/sprint_E.29_manual_publication.md#tutorial-101-validation-corrections--2026-12-09)

## BUG-107 — E.29 learner introduction includes sprint evidence and credential history

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, Foundation page transfer and migration tutorial
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the published CLI tutorial
- **Symptom and cause.** The text beside the mode instructions describes the demo, handover, gallery inventory, chat archive, credential handling and previous replay because the introduction doubled as a handover summary.
- **Fix and verification.** Removed the handover summary and verified that the illustrated lesson still loads a chapter 9 screenshot. [Verification](progress/E.29/sprint_E.29_manual_publication.md#tutorial-101-validation-corrections--2026-12-09)

## BUG-108 — E.29 shortcut uses an unclear retained-app label

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, completed lab entry point
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the published CLI tutorial
- **Symptom and cause.** The retained-app inspection link uses sprint terminology and does not clearly say who can use the completed lab route.
- **Fix and verification.** Renamed the shortcut to explain that it opens the completed lab apps. Both modes reached chapter 9 and preserved the selected mode. [Verification](progress/E.29/sprint_E.29_manual_publication.md#tutorial-101-validation-corrections--2026-12-09)

## BUG-109 — E.29 receiving pull request explanation ends with a detached E.28 link

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, receiving pull request introduction
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the published CLI tutorial
- **Symptom and cause.** A standalone E.28 introduction link follows the E.29 receiving pull request explanation without giving the learner a reason to follow it.
- **Fix and verification.** Removed the detached link and kept the E.29 explanation of the receiving pull request, native check and release. [Verification](progress/E.29/sprint_E.29_manual_publication.md#tutorial-101-validation-corrections--2026-12-09)

## BUG-110 — E.29 leads with internal bug releases and verification history

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, native package selection and migration checkpoints
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the published CLI tutorial
- **Symptom and cause.** A standalone BUG-69 section lists five releases, contract versions and internal verification before setup. The preceding example cites an older page package, so the learner sees competing deployment references before the relevant steps.
- **Fix and verification.** Placed package links in the installation chapters and retained the expected contract checks. All five release assets resolve and all 78 command and SQL blocks match the live baseline. [Verification](progress/E.29/sprint_E.29_manual_publication.md#tutorial-101-validation-corrections--2026-12-09)

## BUG-61 — Progress checkout omits the required evidence branch

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** A default checkout lacks the native helper. The setup names only the repository. [Original setup](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/sprint_E.29_lesson.md#L38)
- **Fix and verification.** Both entry routes now clone the named evidence branch, select the required paths and establish the progress working directory. Fresh checkouts supplied the native helper and SQL. [Verification record](progress/E.29/tests/post-closure-manual-verification.md)

## BUG-62 — Migration commands continue after an unexpected interruption result

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** A plain Bash shell continues after false or a missing marker and can reach deployment after a failed check. [Original interruption block](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/sprint_E.29_lesson.md#L354)
- **Fix and verification.** The grouped Bash blocks require the expected interruption marker and propagate traffic, recovery and deployment failures. All twelve shell scenarios passed. [Verification record](progress/E.29/tests/post-closure-manual-verification.md)

## BUG-63 — VS Code readers cannot see the required native commands

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** The selector hides the CLI blocks referenced by the integrated-terminal instructions. The graphical setup leaves shell paths undefined. [Original VS Code instructions](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/sprint_E.29_lesson.md#L207)
- **Fix and verification.** Both rendered modes now expose the working-directory setup, qualified tool setup and native commands. Browser mode switching and actual native readbacks passed. [Verification record](progress/E.29/tests/post-closure-manual-verification.md)

## BUG-64 — Retained browser case invites a second submission

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** The chapter 9 shortcut points at a completed app while instructing readers to capture its original state and submit again. [Original chapter 9](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/sprint_E.29_lesson.md#L483)
- **Fix and verification.** The retained route now uses read-only assertions. The fresh route checks the original state before permitting a write. Both installed targets refused the fresh-target guards. [Verification record](progress/E.29/tests/post-closure-manual-verification.md)

## BUG-65 — Partner checkout is early in CLI and absent in VS Code

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** The transfer needs only the receiver clone and the partner remote. The CLI clones the partner early and the graphical route assumes it exists later. [Original clone order](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/sprint_E.29_lesson.md#L44) · [Original tag selection](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/sprint_E.29_lesson.md#L171)
- **Fix and verification.** The transfer now clones the receiver, fetches the GitHub sender inside it, and delays the partner checkout until release inspection. Fresh CLI and VS Code replays produced the accepted source tree. [Verification record](progress/E.29/tests/post-closure-manual-verification.md)

## BUG-66 — VS Code operations lack adjacent screenshots

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** The source provides representative pictures for grouped operations. Remote setup, fetch, branch and pick controls are among the uncovered steps. [Original graphical walkthrough](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/sprint_E.29_lesson.md#L57)
- **Fix and verification.** The VS Code instructions now place real dark-theme captures beside the operations. All 68 figures visible in the live VS Code mode loaded successfully. [Verification record](progress/E.29/tests/post-closure-manual-verification.md)
- **FR-14 follow-up.** Added the actual evidence checkout, Bash profile selection and initialized terminal, and the Dark Modern receiver folder chooser. Chromium checked all 72 visible figures and the mode switch in the local and published editions. [Local walkthrough](progress/E.29/sprint_E.29_user_manual.html?mode=vscode) · [Published walkthrough](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode) · [FR-14 verification receipt](progress/E.29/tests/fr14-walkthrough-coverage.json).

## BUG-67 — Standalone chapter 9 uses an undefined checkout path

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** The last assertion uses E29_WORK from chapter 1 after the chapter 9 setup defines only E29_UI_WORK. [Original independent assertion](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/sprint_E.29_lesson.md#L625)
- **Fix and verification.** Chapter 9 now acquires its own progress and tagged application checkouts. Both read-only assertions passed in a separate fresh exercise directory. [Verification record](progress/E.29/tests/post-closure-manual-verification.md)

## BUG-68 — Two gallery links target a retired requirement heading

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** Both login captures retain the pending R29-2 fragment after the heading changed to verified. [Original gallery links](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/progress/E.29/screenshots/captures.json#L16)
- **Fix and verification.** Both gallery evidence links now point to the current R29-2 fragment. The published gallery entries and destination heading were verified. [Verification record](progress/E.29/tests/post-closure-manual-verification.md)

## BUG-70 — Native deployment accepts a directory without project metadata at preflight

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** Source inspection found that native.py checks the project version only when the metadata file exists. Missing metadata permits execution to proceed to credential lookup. [Native preflight](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/sprint-work/E.29/native.py#L16)
- **Fix.** Require the selected checkout to declare SQLcl 25.4.1.0 in readable project metadata before launching SQLcl or looking up credentials. Keep the executable release and build check. [Published helper](https://github.com/rstyczynski/APEX_CICD/blob/b37dc35c5613aec0e73d3236e5bfaa4ebf6bf1b5/sprint-work/E.29/native.py)
- **Verification.** Regression tests covered missing, invalid, incomplete and incompatible metadata and a wrong executable build. All five release tags used by the lesson declare the qualified release. Matching metadata passed a connection-free invocation with the pinned executable. [Verification record](progress/E.29/sprint_E.29_manual_publication.md#deployment-preflight-and-reviewed-release-introduction)

## BUG-71 — E.29 walkthrough screenshots render too large

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 HTML user manual
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-08, post-closure Product Owner review

- **Symptom.** The published walkthrough makes screenshots too large to read comfortably in sequence. In VS Code mode, the narrow built-in Git extension capture fills the same column width as the wide Show Extensions capture above it and takes up more than a screen. [Cropped Product Owner screenshot](progress/bugs/BUG-71-e29-oversized-screenshots.png)
- **Root cause.** The manual applies `width: 100%` to every inline screenshot. This scales the 600 × 850 Git capture to the same display width as the 1204 × 356 Show Extensions capture. [Manual HTML](progress/E.29/sprint_E.29_user_manual.html)
- **Fix.** Regular screenshots use up to two-thirds of the lesson column. Menus and cropped panels use a proportional share based on the width of a regular capture. Inline images retain their aspect ratio, stay within 65% of the viewport height and 34rem, and shrink when space is limited. Each preview opens the original image on click. [Lesson source](progress/E.29/sprint_E.29_lesson.md) · [Local manual](progress/E.29/sprint_E.29_user_manual.html)
- **Verification.** Chrome 158 checked all 10 CLI and 74 VS Code screenshot placements at 1440 × 900, 390 × 844, and 320 × 568. All visible images loaded and fit within their width and height limits without cropping, distortion, upscaling, or page overflow. The built-in Git preview measured 304 × 431 CSS pixels on desktop and 90 × 128 at 390 pixels. Mode switching and opening and closing the original-image viewer passed at all three sizes. The 74 embedded image payloads match the pre-fix manual byte for byte.

## BUG-74 — E.29 manual lacks an introduction to the reviewed release path

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, Hello/World partner transfer manual
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-08, post-closure documentation audit

- **Symptom.** The published CLI and VS Code editions give a lesson summary and replay routes before setup. They leave the reader to piece together how the receiving PR, required check, release tag and downloadable artifact relate to the Home-page change. [Published manual](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode)
- **Root cause.** The lesson introduces PR evidence during candidate review and release identities during the deployment exercise. The opening describes the lab and chapter sequence. [Manual source](progress/E.29/sprint_E.29_user_manual.md#1-prepare-the-exact-application-and-toolchain)
- **Fix.** Publish a shared introduction before setup. It links to E.28 for PR basics and explains how the receiving check, reviewed merge, release tag and native package lead to the verified greeting. [FR-17](docs/srs.md#fr-17--introduce-git-and-github-concepts-in-foundation-manuals)
- **Verification.** Chrome passed both modes on the local and prepared editions. Both live mode URLs served the prepared HTML byte for byte, and the linked E.28 introduction was confirmed live. [Verification record](progress/E.29/sprint_E.29_manual_publication.md#deployment-preflight-and-reviewed-release-introduction)

## BUG-82 — E.29 page replay and migration still disable automatic tag following

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, page transfer and migration walkthrough, Markdown demo and demonstration deck
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-08, post-closure tag-fetch audit

- **Symptom.** The published walkthrough contains eleven uses of `--no-tags` in CLI mode and eight in VS Code mode. The Markdown demo contains eleven and the published deck contains two. The flag appears in the page transfer, its source-attribution check and the corrected BUG-69 migration replay setup. [Published CLI walkthrough](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli) · [Published VS Code walkthrough](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode) · [Markdown demo](progress/E.29/sprint_E.29_increment_demo.md) · [Published deck](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/sprint_E.29_increment_demo.pptx)
- **Root cause.** The transfer and native replay setup combine explicit tag selection with automatic tag suppression, including when fetching a release tag from `origin`. [Lesson source](progress/E.29/sprint_E.29_lesson.md#replay-selection-from-the-recorded-receiving-main)
- **Fix.** The walkthrough, Markdown demo and deck use default Git fetch behavior. The page replay and corrected migration still explicitly fetch the named training tags. [FR-20](docs/srs.md#fr-20--preserve-tag-identity-during-cross-repository-fetches)
- **Verification.** A fresh page replay preserved the receiver’s existing tags and matched the accepted pick’s source tree and attribution. All five corrected release tags fetched with default Git behavior matched their published `SOURCE_SHA` and recorded ZIP digest. Both published modes and the deck matched the revised files byte for byte. [Pages deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/48097645341)

## BUG-92 — E.29 fresh Git clone cannot commit the page transfer without a configured identity

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, page transfer walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** With global and system Git configuration disabled, the historical page cherry-pick fails with `fatal: no email was given and auto-detection is disabled`. The walkthrough assumes a configured committer before the CLI cherry-pick and the VS Code Graph cherry-pick and amend.
- **Fix and verification.** The shared setup now sets a synthetic identity in the exercise clone. With global and system Git configuration disabled, the replay produced the expected source trailer, baseline parent and complete receiving source diff. [Replay evidence](progress/E.29/tests/post-closure-replay-2026-12-08.md)

## BUG-93 — E.29 fresh browser replay starts after the required baseline deployment

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, fresh before-and-after browser walkthrough
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** The fresh route starts with a baseline observation that expects the legacy app, seed history and optional choices. The independent chapter setup only clones the receiver, and chapter 4 installs into the separate migration app. A newly provisioned visual target has none of the required objects.
- **Fix and verification.** Added fresh provisioning, verification and installation of the immutable partner baseline under the visual mapping. Authenticated Chrome confirmed the before/after controls and one exact greeting after refresh. Independent SQL confirmed the original row and both configurations. [Replay evidence](progress/E.29/tests/post-closure-replay-2026-12-08.md)

## BUG-94 — E.29 cleanup can delete its checkout before using the cleanup helper

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, tutorial cleanup
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** Accepting the first removal prompt removes the progress checkout and the only generated role input before the Oracle cleanup commands. The later block requests all historical profiles, and an independent chapter 9 sparse checkout excludes the helper. The appended cleanup exists only in generated Markdown and is lost on regeneration.
- **Fix and verification.** Moved cleanup into the lesson source and limited it to fresh targets with a role file created in the exercise. The clone-removal block refused before database cleanup. Both Oracle targets and their private role files and application clones were removed, and both progress checkouts remained. [Replay evidence](progress/E.29/tests/post-closure-replay-2026-12-08.md)

## BUG-95 — E.29 failed target preparation leaves an unusable role file

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, fresh target preparation
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-08, post-closure replay
- **Symptom and cause.** The previous provisioning attempt returned ORA-20401 for an occupied schema. The helper writes its newly generated password before Oracle accepts the target, so the file survives the refusal and the next attempt on the same path fails with `FileExistsError`.
- **Fix and verification.** Kept exclusive reservation and removed the reserved file on provisioning failure. Two live refusals on the same path both reached Oracle and left the path absent. An existing file remained intact. [Replay evidence](progress/E.29/tests/post-closure-replay-2026-12-08.md)

## BUG-111 — E.29 routes learner SQLcl commands through a Python launcher

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, learner execution of the native Oracle and SQLcl workflow
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the trainee walkthrough
- **Symptom and cause.** The CLI and VS Code learner instructions ask trainees to invoke `native.py` for native deploy, migration, and verification steps. They describe the runner's internals instead of showing the actual SQLcl entry point and arguments.
- **Fix.** Both modes now show direct SQLcl calls for deployment, migration, and verification and direct SQL*Plus calls for provisioning and cleanup. SQLcl saves connections in the exercise’s private directory. Each deploy checks for a successful Liquibase update because the pinned client can exit zero after rejecting command arguments. The deployment SQL quotes both paths.
- **Verification.** Rebuilt the Markdown and HTML and checked the Bash blocks for syntax and launcher regressions. On the local Podman lab, a disposable workspace schema passed direct provisioning, duplicate refusal, concurrent SQLcl sign-in, the 36-changeset baseline deployment with spaces in both input paths, the expected Hello rollback, and SQL*Plus cleanup. The browser and full migration sequence were outside this verification run. [E.29 learner source](progress/E.29/sprint_E.29_lesson.md)

## BUG-112 — E.29 combines distinct partner transfer actions in one step

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, learner partner transfer and receiving review
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the trainee walkthrough
- **Symptom and cause.** The transfer block combines remote registration, fetching, branch creation, cherry-picking and verification. Learners have no checkpoint between updating their view of partner history and selecting the tagged change.
- **Fix and verification.** Split the CLI and VS Code replay into numbered steps with checkpoints. Fetching partner history, fetching the fixed tags, creating the branch, cherry-picking and reviewing each have their own instructions. The optional pull runs only on a clean partner checkout on main. In two fresh receiver clones, the CLI blocks and the Git equivalents of the VS Code actions produced the reviewed two-file source tree, historical parent and full source attribution. The optional pull fast-forwarded the separate partner clone, left the receiver branch unchanged and refused a dirty partner checkout. The rebuilt manual passed static checks.

## BUG-113 — E.29 can fetch from the wrong checkout and close the training shell

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, partner transfer and learner terminal
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner replay
- **Symptom and cause.** The partner remote and fetch appeared in the progress checkout. Git could not fetch the receiving baseline tag from the progress repository's origin. The walkthrough's persistent Bash error-exit setting closed the terminal on that failure.
- **Fix and verification.** The commands select the receiver path directly. Explicit failure checks stop dependent operations inside their block. Reproduced a missing tag from the progress directory and confirmed that the shell stayed open. Fetched the published baseline tag successfully in the learner’s actual receiver clone, which remains on main.

## BUG-114 — E.29 CLI reviews a historical PR without creating a trainee PR

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, learner receiving pull request
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the trainee walkthrough
- **Symptom and cause.** The CLI exercise ends the trainee’s work at a local cherry-pick, then opens the already-merged PR #1. The receiver’s shared main already includes the transferred change.
- **Fix and verification.** The CLI trainee publishes a run-specific base from the recorded baseline and a head containing their cherry-pick, then opens, reviews, and merges their own PR. The introduction diagrams the transfer and PR direction. The real receiver accepts merge commits and its native workflow filters for the shared main. Exact push commands succeeded on a disposable Git remote, producing the expected two-file comparison and a local merge without changing shared main. GitHub CLI arguments were checked with a test double. Hosted PR creation remains the trainee’s action. [E.29 learner source](progress/E.29/sprint_E.29_lesson.md)

## BUG-115 — E.29 setup jargon obscured the learner's APEX sign-in

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The introduction exposed internal schema names before explaining what the learner installs or signs in to.
- **Fix.** Explained what prerequisites create, what the exercise deploys, and which user opens the app. Recorded in walkthrough 1.0.2. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-116 — E.29 cherry-pick hid its commit and semantic message behavior

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The learner was asked to cherry-pick without knowing Git creates a commit immediately or reuses the source message.
- **Fix.** Explained the default message, source attribution and how to edit the subject. Recorded in walkthrough 1.0.6. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-117 — E.29 commit inspection and message editing lacked separate steps

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Full message, recent history and editing were treated as one action, obscuring when amend is safe.
- **Fix.** Separated message and history, and placed amend and follow-up guidance after a successful pick. Recorded in walkthrough 1.0.7. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-118 — E.29 the CLI required a redundant cherry-pick attribution assertion

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The learner had to run a shell comparison of Git's source trailer after inspecting the commit.
- **Fix.** Removed the extra assertion from the CLI route. Recorded in walkthrough 1.0.8. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-119 — E.29 repeated Git assertions obscured the received content

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Parent, tag and tree comparisons repeated guarantees Git already supplies in the learner sequence.
- **Fix.** Kept the native transfer steps and the meaningful content review. Recorded in walkthrough 1.0.9. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-120 — E.29 the receiving PR diagram did not follow the established visual model

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The new exercise's diagram used a different visual structure from E.28.
- **Fix.** Replaced it with a draw.io export aligned with the E.28 model. Recorded in walkthrough 1.1.1. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-121 — E.29 pR base setup introduced unnecessary local branch preparation

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The historical starting point already existed as a tag, but the practice base used extra setup.
- **Fix.** Pushed the tagged commit directly to the practice base. Recorded in walkthrough 1.1.2. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-122 — E.29 pR push examples masked native Git path errors

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The CLI wrapped receiver path setup and failure behavior in shell substitutions.
- **Fix.** Passed the receiver path directly and let Git report errors. Recorded in walkthrough 1.1.3. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-123 — E.29 pR branch aliases obscured the names GitHub would show

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Multiple variables hid the two actual practice branch names.
- **Fix.** Put both branch names in the Git commands. Recorded in walkthrough 1.1.4. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-124 — E.29 the PR base refspec peeled a lightweight tag unnecessarily

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The extra commit dereference complicated a direct push from the exercise tag.
- **Fix.** Used the lightweight tag directly while retaining the branch destination. Recorded in walkthrough 1.1.5. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-125 — E.29 the CLI PR review omitted the GitHub web interaction

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The learner could create a PR without knowing where to review the diff in GitHub.
- **Fix.** Showed the native browser-opening command and the Files changed view. Recorded in walkthrough 1.1.6. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-126 — E.29 pR screenshots omitted the full review context

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** A partial view did not show how the Conversation and Files changed pages related to the same PR.
- **Fix.** Published both full-page views from the same practice PR. Recorded in walkthrough 1.1.7. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-127 — E.29 practice branch isolation lacked an explanation

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The branch names included an opaque suffix derived from the exercise directory.
- **Fix.** Explained how that suffix gives each learner a separate head and base. Recorded in walkthrough 1.1.8. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-128 — E.29 practice branch names repeated the suffix expression

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The two branch names duplicated shell parameter expansion and made it hard to see the shared value.
- **Fix.** Assigned the suffix once and reused it. Recorded in walkthrough 1.1.9. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-129 — E.29 cLI transfer instructions ran from the support checkout

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The learner's working directory was the progress repository, so Git examples repeatedly redirected to the receiver.
- **Fix.** Moved the CLI transfer and PR work into the receiver and used the progress checkout for support files. Recorded in walkthrough 1.1.10. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-130 — E.29 the merge command added a distracting shell guard

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The saved PR URL was wrapped in a custom parameter error at a step where GitHub CLI handles invalid input.
- **Fix.** Passed the URL variable directly to the merge command. Recorded in walkthrough 1.1.11. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-131 — E.29 the partner clone command exceeded the terminal block width

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Long URL and destination operands appeared on the same line.
- **Fix.** Wrapped the clone command at its argument boundaries. Recorded in walkthrough 1.1.12. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-132 — E.29 optional partner synchronization used redundant Bash tests

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** An optional native pull was hidden behind several shell guards.
- **Fix.** Reduced the step to a single fast-forward pull. The following edition removed the optional step entirely. Recorded in walkthrough 1.1.13. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-133 — E.29 the partner was pulled immediately after a fresh clone

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** A new clone already had the required history and later release steps select fixed tags.
- **Fix.** Removed the redundant pull. Recorded in walkthrough 1.1.14. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-134 — E.29 the ZIP deploy looked like a second way to cherry-pick

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The transition omitted the difference between selecting source and installing an application release.
- **Fix.** Explained why the learner deploys a release ZIP after reviewing the source. Recorded in walkthrough 1.1.15. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-135 — E.29 chapter 4 steps lacked a purpose

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Checkout, tags, downloads and installs were shown before the learner knew what each one accomplishes.
- **Fix.** Added purpose at each step from release selection to the browser checkpoint. Recorded in walkthrough 1.1.16. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-136 — E.29 the lab check depended on the wrong relative directory

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The documented relative path failed from the exercise parent directory.
- **Fix.** Addressed the script through the recorded progress checkout. Recorded in walkthrough 1.1.17. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-137 — E.29 the lab check rejected a new shell before reporting tool availability

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** A hidden tool-cache environment variable was assumed in a fresh shell.
- **Fix.** Documented tool selection in that edition. Later editions put Java and SQLcl on PATH before a readable startup check. Recorded in walkthrough 1.1.18. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-138 — E.29 required tools and pinned builds were not validated at startup

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Learners reached deployment without knowing which tools were missing or mismatched.
- **Fix.** Added one numbered read-only check for both modes before cloning, with installation guidance in the prerequisites. Recorded in walkthrough 1.2.0. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-139 — E.29 native examples assumed a private SQLcl executable path

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The walkthrough used a checkout-specific executable path after the learner had configured the shell.
- **Fix.** Ran SQLcl from PATH using the pinned build. Recorded in walkthrough 1.2.0. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-140 — E.29 tool PATH and lab checks appeared too late

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** A trainee could run the check before knowing where to select the pinned tools, and lab readiness was checked deeper in the exercise.
- **Fix.** Put the macOS PATH instructions immediately before the tool check and moved the lab check beside progress checkout setup. Recorded in walkthrough 1.2.1. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-141 — E.29 schema provisioning mixed reference SQL and learner action

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The reader could not tell whether they should paste the SQL or run the Bash action, and success was unclear.
- **Fix.** Identified the one action, folded reference SQL and showed the expected saved connection result. Recorded in walkthrough 1.2.2. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-142 — E.29 release deployment commands were buried in Bash scaffolding

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Repeated wrapper logic obscured the native command that the learner was meant to practice.
- **Fix.** Exposed PROJECT DEPLOY directly at each native release step. Recorded in walkthrough 1.2.3. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-143 — E.29 sQLcl home setup was a separate Bash exercise

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Learners had to create private SQLcl directories and helper state by hand before provisioning.
- **Fix.** Created the private SQLcl directory during target setup. Recorded in walkthrough 1.2.4. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-144 — E.29 deployment and browser examples duplicated read-only SQLcl checks

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Separate copies of tool and log checks added material the learner had to maintain in the shell.
- **Fix.** Reused the same read-only checks beside the native commands. Recorded in walkthrough 1.2.4. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-145 — E.29 the baseline clone repeated tag selection

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The CLI cloned the partner, fetched the same tag and then selected it in separate operations.
- **Fix.** Cloned the partner directly at the baseline tag. Recorded in walkthrough 1.2.5. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-146 — E.29 the walkthrough made fetch and clone look interchangeable

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Both actions took data from the same partner without explaining their different destinations.
- **Fix.** Explained that fetch makes the partner commit available inside the receiver and clone provides a separate working copy for the release. Recorded in walkthrough 1.2.6. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-147 — E.29 repeating schema setup failed silently

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** An existing exercise marker caused an unexplained early return.
- **Fix.** Explained the already-prepared state and the next step. Recorded in walkthrough 1.2.7. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-148 — E.29 the walkthrough pasted provisioning internals into the learner's shell

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Password generation, logging and schema setup dominated the learner action.
- **Fix.** Put setup next to the repository SQL and showed one invocation with the expected connection name. Recorded in walkthrough 1.2.8. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-149 — E.29 the lab could fail after the learner had completed Git work

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Lab readiness and target setup first appeared alongside deployment.
- **Fix.** Moved both to Chapter 1 before cloning application repositories. Recorded in walkthrough 1.2.9. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-150 — E.29 a retained app produced an unclear baseline refusal

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The error suggested an unrelated chapter when the learner already had a baseline or update.
- **Fix.** Identified the resume point based on the installed Home page. Recorded in walkthrough 1.2.10. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-151 — E.29 the baseline step had no clear state check on rerun

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** A learner could treat the initial installation as a repeat step on an existing app.
- **Fix.** Added an explicit empty-target or resume route. Later versions expressed the route in the lesson instead of an inline SQL guard. Recorded in walkthrough 1.2.11. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-152 — E.29 the Home page update was prepared before learners confirmed the baseline

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The order made the clean install look like it required a previously installed package.
- **Fix.** Ordered baseline download, deployment and confirmation before the update in both modes. Recorded in walkthrough 1.2.12. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The previously recorded Chapter 9 native browser replay exercised the baseline and update in sequence on the separate practice app. The tutorial now ends in Chapter 4.

## BUG-153 — E.29 baseline deployment accumulated a custom state wrapper

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** A shell case statement and SQL probes distracted from the native deploy.
- **Fix.** Kept the version check and PROJECT DEPLOY and put resume guidance in prose. Recorded in walkthrough 1.2.13. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-154 — E.29 the baseline example omitted expected deployment output

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Learners could not tell an initial Liquibase run from a successful no-op repeat.
- **Fix.** Published both expected outputs using the observed changeset counts. Recorded in walkthrough 1.2.14. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-155 — E.29 reset recovery omitted the saved SQLcl connection

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Removing the exercise target also removed the saved connection, leaving Unknown connection at deploy time.
- **Fix.** Linked the error to the target setup and explained the saved connection lifecycle. Recorded in walkthrough 1.2.15. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-156 — E.29 a clean clone was missing three setup files

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The live guide was newer than the progress checkout and referenced files that existed only locally.
- **Fix.** Published the setup shell file, adjacent SQL and read-only checks, and pinned every setup route to the matching walkthrough tag. Recorded in walkthrough 1.2.16. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Fresh tagged checkouts in both modes found the three setup files. Startup passed in Bash and the VS Code integrated terminal.

## BUG-157 — E.29 baseline sign-in named the account without the password source

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The trainee saw LAB_USER at the prompt with no reminder of the setup password.
- **Fix.** Put the password-manager and lab-operator routes beside baseline sign-in. Recorded in walkthrough 1.2.17. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The dated changelog records the correction. This backfill records the documented change and makes no additional runtime claim.

## BUG-158 — E.29 instructions missed the saved password on the prepared Mac

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The instructor lab already had a local credential file, while the instructions described only the new-lab setup.
- **Fix.** Added a command that prints only LAB_USER from the existing local file. Recorded in walkthrough 1.2.18. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The exact rendered command returned one value from the prepared Mac without recording the password in the HTML or verification output.

## BUG-159 — E.29 chapter 4 asked learners to prepare data for a different exercise

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The extra choices and verification narrative belonged to the separate browser submission exercise.
- **Fix.** Reduced Chapter 4 to a check of the actual updated Home page and linked the separate exercise at that time. Recorded in walkthrough 1.2.19. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The rendered Chapter 4 checkpoint contained no setup SQL. The separate Chapter 9 exercise still contained the choices SQL in that edition.

## BUG-160 — E.29 the updated Home page check omitted its sign-in details

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** A learner returning to the app had to hunt for the username and password instructions.
- **Fix.** Placed LAB_USER and the same password lookup at the update checkpoint. Recorded in walkthrough 1.2.20. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Both published modes showed LAB_USER and the local password lookup with the updated Home page.

## BUG-161 — E.29 the updated Home page had no marked expected result

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The trainee had to infer which control changed from a text description alone.
- **Fix.** Added a real app screenshot with the changed action outlined. Recorded in walkthrough 1.2.20. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The live desktop and narrow viewport checks confirmed the visible outline aligns with the updated button.

## BUG-162 — E.29 the page-transfer lesson continued past its intended finish

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The learner had already fetched, picked, reviewed, and deployed the change but still faced several new chapters.
- **Fix.** Ended the core lesson at Save partner greeting. Recorded in walkthrough 2.0.0. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The published CLI and VS Code modes were checked for exactly four numbered chapters and the marked final checkpoint.

## BUG-163 — E.29 the advanced migration had no separate exercise or backlog item

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129 and PBI-134, page transfer and advanced migration exercise
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** Foundation and consumer cutovers were embedded in the page-transfer lesson with no distinct learning goal or handoff.
- **Fix.** Moved Chapters 5–8 to the PBI-134 exercise draft and design. Recorded in walkthrough 2.0.0. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The [exercise draft](docs/training/advanced-foundation-migration/exercise.md) contains the four moved sections and links to the [design](docs/training/advanced-foundation-migration/design.md). A new learner replay of the advanced draft remains planned.

## BUG-164 — E.29 cleanup and the historical browser replay extended the core finish

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, E.29 learner walkthrough
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review or replay, recorded retrospectively
- **Symptom and cause.** The post-deployment inspection and cleanup read like required chapters for all learners.
- **Fix.** Made cleanup optional and kept the former browser replay at the historical source tag. Recorded in walkthrough 2.0.0. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** The new published lesson contains optional cleanup and links to the [historical walkthrough source](https://github.com/rstyczynski/APEX_CICD/blob/training/e29/walkthrough-v1.2.20/progress/E.29/sprint_E.29_lesson.md#resume-the-prepared-before-and-after-browser-case).

## BUG-165 — E.29 baseline check has no marked screenshot

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, baseline APEX checkpoint
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the Chapter 4 baseline checkpoint
- **Symptom and cause.** The baseline checkpoint described the expected Home page in text only. The partner update already had a screenshot with the changed action marked.
- **Fix.** Added the captured baseline Home page with **Create greeting** outlined using the same presentation as the partner update. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Rebuilt the shared walkthrough and checked the two images and their annotations for both learner modes.

## BUG-166 — E.29 cleanup is missing from chapter navigation

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, learner cleanup
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the shortened walkthrough
- **Symptom and cause.** Optional cleanup was moved into a collapsible block under Chapter 4 and lost its entry in the table of contents.
- **Fix.** Restored Cleanup as an unnumbered chapter-level section while keeping it optional. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Rebuilt the shared walkthrough and verified the Cleanup heading and its table-of-contents link. The existing cleanup commands are unchanged.

## BUG-167 — E.29 introduction does not explain the two deployments

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, learner overview and deployment sequence
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of the Chapter 4 handoff
- **Symptom and cause.** The opening names a baseline and an update in passing. It does not explain that the learner first installs the original app and then applies the partner update to the same target.
- **Fix.** Added a numbered overview in both modes that names the before and after buttons, ZIP versions and the same app ID. The PR step describes the action for each mode. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Rebuilt the shared walkthrough and checked the overview, both mode-specific PR actions and the version footer.

## BUG-168 — E.29 VS Code learners do not create their own PR

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, learner receiving PR
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-09, Product Owner review of CLI and VS Code parity
- **Symptom and cause.** The CLI path creates and merges a learner PR, while the VS Code path ends its practice at the cherry-pick and switches to an already merged example.
- **Fix.** Share the practice PR commands in both modes and run them in integrated Bash for VS Code. The common head push works from either exercise branch. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Ran the updated PR commands in VS Code integrated Bash. The [practice PR](https://github.com/rstyczynski/APEX_CICD_E.29/pull/7) contained the two expected APEX file changes and merged into its practice base. Compared the shared main ref before and after the replay.

## BUG-169 — E.29 VS Code selects an unrelated baseline tag

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, VS Code baseline deployment
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, clean-checkout replay of published E.29 2.1.0 in VS Code
- **Symptom and cause.** The baseline clone instructions tell the learner to choose v1.1.3, which resolves to commit `62fa8ff`. The 1.1.4 ZIP is verified against `training-bug69-legacy` at commit `cbca145`. The older tag is a historical release and adds an unnecessary checkout before selecting the verified tag.
- **Fix.** Removed the older tag instruction and screenshot. The learner now selects the verified tag once. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Reran from an empty target on the validation VM. The verified 1.1.4 ZIP deployed from the single selected release tag, and a fresh LAB_USER sign-in displayed Create greeting on app 829003. [Replay receipt](progress/E.29/tests/vscode-published-2.1.0-replay.md)

## BUG-170 — E.29 VS Code amend step omits the save prompt

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, VS Code cherry-pick attribution
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-09, clean VS Code profile graphical replay
- **Symptom and cause.** After editing the commit message and choosing **Commit**, VS Code asks whether to save the changes to COMMIT_EDITMSG. The save instruction was separated from the commit action by the example screenshots. Choosing **Don't Save** loses the attribution.
- **Fix.** Moved the **Save** instruction directly after the **Commit** action and kept the screenshot of the prompt. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Chose **Save** in the actual dialog, then verified the original partner commit ID in the amended commit and matched the two received files against the reference tag. [Replay receipt](progress/E.29/tests/vscode-published-2.1.0-replay.md)

## BUG-171 — E.29 asks learners to requalify published ZIPs

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, baseline and Home page deployment instructions
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-10, Product Owner review of the Chapter 4 deployment goal
- **Symptom and cause.** The learner downloaded checksum and source identity files and ran a custom comparison script for both already published ZIPs. Release qualification interrupted the lesson’s native application deployment.
- **Fix.** Download only the two named ZIPs and select the release tags for their SQLcl project configuration. Keep release qualification in the existing maintainer evidence. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Rebuilt the shared walkthrough and exercised the exact two release download commands against GitHub from an empty directory.

## BUG-172 — E.29 baseline download does not explain where the ZIP came from

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, baseline release download
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-10, Product Owner review of the Chapter 4 download
- **Symptom and cause.** The step gives the download command without explaining that the partner built and uploaded the baseline ZIP before the exercise.
- **Fix.** Explained the package’s origin and linked the exact GitHub release beside the shared download command. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Confirmed the published release contains the baseline ZIP and rebuilt the shared CLI and VS Code walkthrough.

## BUG-173 — E.29 practice PR does not produce the deployed update

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, learner PR-to-package handoff
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-10, Product Owner review of Chapters 3 and 4
- **Symptom and cause.** The trainee merges a Home page change into a practice branch. Chapter 4 deploys a previously published update ZIP whose source comes from a different branch. The learner's merge does not contribute to the installed application.
- **Fix.** Start the practice PR at the 1.1.4 baseline tag so it inherits the mapped installer. In both modes, check out the PR merge, generate the 1.2.1 ZIP with native SQLcl PROJECT, and deploy that ZIP to the app installed from 1.1.4. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Replayed two merges with source matching hosted practice PRs, installed the baseline on a fresh isolated target each time, built and deployed both updates, and confirmed the button change as `LAB_USER`. The two local HTML modes exposed the same commands. [Replay evidence](progress/E.29/sprint_E.29_tests.md#e29-300-practice-pr-package-replay)

## BUG-174 — E.29 displays the entire startup tool check

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, CLI and VS Code startup instructions
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-10, Product Owner review of the Chapter 1 tool check
- **Symptom and cause.** Both modes display the full Bash implementation of the tool check. The trainee needs only the command and its results.
- **Fix.** Put the check in the progress checkout and show one Bash invocation after the checkout. The VS Code integrated terminal sets the checkout path before calling the same script. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Ran the displayed command with the pinned tools and received eleven numbered OK results. In an isolated PATH, an incompatible Java, missing SQLcl and missing GitHub sign-in were reported together, with an unsuccessful exit and a pointer to the prerequisites.

## BUG-175 — E.29 leaves the generated release uncommitted

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, CLI and VS Code update build
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-10, Product Owner review of the receiver working tree
- **Symptom and cause.** SQLcl writes release metadata and changelogs during the build. The tutorial shows SQLcl asking for a commit, then goes straight to deployment and leaves those changes unstaged.
- **Fix.** Explain the generated files and commit them on the local build branch before deployment. Keep the ZIP in the ignored artifact directory. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** Ran the documented step in the disposable receiver from the baseline-first replay. It committed only the generated release metadata and files, left a clean working tree, and preserved the generated ZIP byte for byte.

## BUG-176 — E.30 packaging assumes one merged promotion PR per branch pair

- **Item** PBI-130, CLI and VS Code packaging
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-11, learner-run rollback
- **Symptom and cause.** GitHub retains a merged promotion PR after the target branch is restored. The packaging block rejects the branch pair when a subsequent promotion leaves two merged PR records.
- **Fix.** Match the fetched main commit to the merge commit of the corresponding release-to-main PR. Direct the learner to finish the promotion when there is no match.
- **Verification.** Verified the restored baseline against live GitHub and exercised the exact displayed Bash block with controlled PR lists in an isolated clone. [Verification](progress/E.30/tests/packaging-resume.md#matching-the-current-main-commit)

## BUG-177 — E.30 greeting check omits the prepared lab password command

- **Item** PBI-130, CLI and VS Code post-deployment greeting check
- **Severity** low
- **Status** fixed
- **Discovered** 2026-12-11, learner review of the sign-in instructions
- **Symptom and cause.** The sign-in instructions refer back to the baseline password without showing how to look up the prepared Mac’s saved password.
- **Fix.** Reuse the E.29 Bash block at the post-deployment sign-in and keep the initialization or lab-operator password instructions.
- **Verification.** Compared the displayed block byte for byte with E.29 and ran it against a synthetic prepared-lab file. The command returned only the `LAB_USER` entry.

## BUG-178 — E.30 demonstrated name validation after the entry was saved

- **Item** PBI-130, CLI and VS Code post-deployment demo
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-11, learner review of the Home page dropdown demonstration
- **Symptom and cause.** Home selects a World entry that already exists. The old release rejected the value only when that entry was used to save a greeting, after it was already selectable.
- **Fix.** Check the length in the World entries guard on create or rename. The five-character demo shows a refused `World!` followed by a successful `World` in the same form.
- **Verification.** Qualified the native ZIP and reproduced the form behavior on an isolated APEX app. [Verification](progress/E.30/tests/world-entry-validation.md)

## BUG-179 — E.30 requires a separate checkout for one SQL file

- **Item** PBI-130, CLI and VS Code learner setup
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-11, learner review of the Chapter 2 clone instructions
- **Symptom and cause.** The lesson clones E.30 verification materials into a fixed folder for a single SQL file. An existing materials folder can stop the learner before cloning the receiver.
- **Fix.** Clone the receiver directly and embed the versioned verification SQL in the Chapter 4 Bash block. Keep the earlier verification bookmark.
- **Verification.** Cloned the hosted receiver in an isolated folder containing an existing materials directory, then ran the exact generated verification block on a separate native 1.3.1 deployment. SQLcl reported both boundary cases and both World values passed.

## BUG-180 — E.30 SYS password lookup misses rebuilt labs

- **Item** PBI-130 and FR-25, CLI and VS Code provisioning
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-11, learner replay in a new terminal
- **Symptom and cause.** The lookup assumed the default platform state directory when the earlier shell variable was absent. Podman rebuilds put the active file in a dated state directory.
- **Fix.** Use the explicitly selected state directory when set. In a new shell, discover default and rebuilt locations and ask the learner to select the running lab when more than one file exists. Show only `ORACLE_PASSWORD`. Edition 2.3.2 instead reads the build credential from the most recent dated Foundation state file for local provisioning and cleanup.
- **Verification.** Ran the earlier lookup with synthetic files in fresh Bash. Replayed 2.3.2 from a clean terminal with stdin closed against the real local lab and confirmed no SYS prompt and no password in the log.

## BUG-181 — E.30 baseline download starts after provisioning refuses an occupied target

- **Item** PBI-130 and FR-25, E.30 Chapter 1
- **Status** fixed
- **Discovered** 2026-12-11, learner restart
- **Symptom and cause.** A new exercise folder reached baseline installation after ORA-20401 stopped provisioning on the occupied E.30 schema. The folder had no saved connection and SQLcl reported an unknown connection.
- **Fix.** Explain how to find and reopen the exercise that owns the target. Check for the current exercise’s ownership marker before baseline download.
- **Verification.** Confirmed the symptom against the learner’s recorded ownership metadata without changing the app or checkout. Exercised the exact displayed baseline block with owned and unowned fixtures and verified download is skipped for an unowned folder.

## BUG-182 — E.29 prompts for SYS on the local Podman lab

- **Item** PBI-129, CLI and VS Code initialization and cleanup
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-11, learner replay of walkthrough 3.2.0
- **Symptom and cause.** The pinned 3.2.0 helper always selected the external PDB administrator prompt, including for the stock Podman endpoints.
- **Fix.** Share E.30’s local SQL administration method. For the stock endpoints, initialize and clean up via the Oracle OS account inside the Podman database container. Keep the hidden SYS prompt for an external PDB. [E.29 changelog](progress/E.29/sprint_E.29_lesson.md#version-history)
- **Verification.** On the running local Podman lab, verified the workspace and ORDS, created a disposable `E29_VISUAL` schema, saved its SQLcl connection, removed it, and confirmed the existing `E29_QUALIFIED` schema remained. The test rejected any attempt to prompt for SYS. Verified external route selection separately with a test double.

## BUG-185 — E.30 tagging repeats the release-to-main review

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, E.30 tagging and deployment in CLI and VS Code modes
- **Severity** medium
- **Status** locally corrected
- **Discovered** 2026-12-11, Product Owner review

- **Symptom and cause.** The tag step repeats the preceding PR review with shell queries, commit comparisons and tag recovery logic.
- **Fix.** Tag practice main after the merge using Git directly. Use a single checksum comparison before deploying the ZIP from release. [E.30 changelog](progress/E.30/sprint_E.30_version_history.md#version-history)

- **Verification, 2026-12-11.** In disposable Git repositories, the displayed commands tagged and checked out the release-to-main merge. Git refused duplicate tag creation, and the checkout command resumed successfully. The deployment block reached the SQLcl invocation with matching fixture bytes and stopped with changed bytes. The local browser showed and copied all three changed Bash blocks in both modes and displayed version 2.4.3. This replay covered PBI-130 and the Git and document parts of FR-5, FR-8, FR-14, and FR-15. Hosted promotion, Oracle deployment, and live publication were outside this replay.

## BUG-186 — E.30 VS Code mode lacks adjacent editor walkthrough captures

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, VS Code mode under FR-14
- **Severity** high
- **Status** corrected in edition 3.1.0.
- **Discovered** 2026-12-11, Product Owner review

- **Symptom.** The VS Code mode relies on shared command blocks and a few overview captures. Learners lack adjacent editor views for cloning, review, branch creation, cherry-pick, release, and cleanup.
- **Fix and replay.** Rebuilt the editor route with the built-in Git and Source Control Graph, GitHub inside the integrated browser, and Oracle SQL Developer for VS Code. Captured the connected SQLcl panel for native PROJECT operations and SQL Worksheet for query and script results. [Git and PR rehearsal](progress/E.30/tests/vscode-release-rehearsal.md), [hosted CI and extension replay](progress/E.30/tests/sqlcl-25.4.2-qualification.md#hosted-ci-and-oracle-sql-developer-replay)


## BUG-189 — E.30 fresh runs compete for one training schema

- **Originating sprint** [E.30](PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, CLI fresh-run database setup
- **Severity** high
- **Status** fixed locally
- **Discovered** 2026-12-11, learner replay
- **Symptom and cause.** A new exercise folder still requests `E30_LEARNER` and app `830016`. With that target in use, setup stops at `ORA-20401`.
- **Fix.** Allocate a free app and matching schema per run. Use the run’s own saved mapping and retain cleanup support for the legacy target. [E.30 changelog](progress/E.30/sprint_E.30_version_history.md#version-history)
- **Verification.** Two fresh exercise targets installed the baseline on the occupied local PDB. Each cleanup preserved the other live app. [Replay](progress/E.30/tests/independent-learner-targets.md)

## BUG-193 — Installer starts database work without checking VM capacity

- **Originating sprint** [E.31](PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman)
- **Item** PBI-136, native Oracle/APEX/ORDS installation and VM inspection manual
- **Severity** high
- **Status** open — correction implemented locally; verification not run by Product Owner instruction
- **Discovered** 2026-12-13, post-closure Product Owner execution

- **Symptom.** The preserved another installation reached ORDS before the 12-GiB apex-cicd VM killed Java under global memory pressure. Five database containers and retained services shared that VM. The manual did not provide a clear sequence for reading VM/container memory and storage before installation. [Observed evidence and correction boundary](progress/bugs/e31-installer-corrections-20261213.md).
- **Root cause.** Initialization checked pins, ownership and ports but did not admit against available CPU/memory/storage or account for retained versus selected replacement workloads.
- **Fix.** Added native capacity admission before database work/cleanup, repeated storage/memory measurement after downloads, selected-only conservative reclaim accounting, and an immediate available-memory guard before ORDS Java startup. Added VM/container/volume/network/storage inspection instructions to the [manual](progress/E.31/sprint_E.31_user_manual.md#read-what-is-inside-the-apex-cicd-vm).
- **Verification.** Not executed, as explicitly instructed. Focused assertions are prepared. Remains open until low-capacity refusal before mutation, replacement reclaim accounting and the affected real native paths are verified. No prior E.31 gate is claimed for this changed source.

## BUG-194 — Native installation failure hides the failed stage and confirmed OOM cause

- **Originating sprint** [E.31](PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman)
- **Item** PBI-136, native installer diagnostics
- **Severity** high
- **Status** open — correction implemented locally; verification not run by Product Owner instruction
- **Discovered** 2026-12-13, post-closure Product Owner execution

- **Symptom.** ORDS Java was killed; the adapter reported only Native install failed; cached defaults retained. Native container events later proved exit137 and the VM journal identified OOM in that exact installer container. [Evidence](progress/bugs/e31-installer-corrections-20261213.md#observed-failures-before-correction).
- **Root cause.** The native pipeline did not emit stage boundaries and the adapter discarded the nonzero exit detail without consulting native events/kernel evidence for the automatically removed installer container.
- **Fix.** Added named native stages and stage/exit failure messages; correlate bounded Podman events with kernel OOM evidence before identifying the cause. Exit137 without matching evidence remains unconfirmed SIGKILL. No credential/raw kernel dump is emitted.
- **Verification.** Assertions for matching and unrelated OOM evidence are prepared but not run. Remains open pending diagnostic verification under the explicit no-tests instruction.

## BUG-195 — Default overwrite refuses the legacy shared network instead of replacing owned APEX data

- **Originating sprint** [E.31](PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman)
- **Item** PBI-136, default all-owned-stack/data replacement with unrelated workload retention
- **Severity** high
- **Status** open — correction implemented locally; verification not run by Product Owner instruction
- **Discovered** 2026-12-13, post-closure Product Owner execution

- **Symptom.** Default --install refused with Untargeted container uses selected network: e12-regression-db. Advising a new preserved stack avoided the required overwrite and contributed additional memory demand. [Observed command and evidence](progress/bugs/e31-installer-corrections-20261213.md#observed-failures-before-correction).
- **Root cause.** The removal planner treated a shared network like shared database storage and made network deletion mandatory for replacement, even though native Podman can retain the network while replacing the owned containers and volumes.
- **Fix.** Default replacement retains only a network required by an untargeted consumer, records/verifies its native identity in the existing home lifecycle record, and replaces the selected owned DB/ORDS/data/config/static resources. It does not switch to preservation or remove/disconnect e12-regression-db. Shared volume/secret consumers and standalone network removal remain guarded. The manual separates default overwrite from optional two-stack preservation.
- **Verification.** Focused network-retention, owned-data selection and identity/retry assertions are added but not executed. Real legacy replacement and unrelated data/connectivity retention remain unverified for this correction. Keep open until verified; the closed sprint's earlier evidence is not retroactively changed.

## BUG-196 — Existing-volume refusal does not identify the resource type

- **Originating sprint** [E.31](PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman)
- **Item** PBI-136, preservation-install error message
- **Severity** medium
- **Status** open — message correction implemented; tests not run by Product Owner instruction
- **Discovered** 2026-12-13, post-closure Product Owner execution

- **Symptom.** Repeating --install --preserve-existing --stack another reports Selected resource exists and is not scheduled for cleanup: apex-another-data. The Containers view does not show that persistent volume, making the error unclear. [User-provided view](progress/bugs/BUG-196-user-container-view.png). A read-only native volume inspection confirmed foundation/another ownership labels; the corresponding selected-container inventory was empty.
- **Root cause.** The collision guard knows the native resource kind but omits it from its error text. Refusing to overwrite an existing volume under preservation is intentional; the defect is the explanation, not the data protection.
- **Fix.** Include container/volume/network/secret in the error. For a volume, explain that it is persistent, survives deletion of a container, and is not overwritten by --preserve-existing. The manual identifies Podman Desktop's Volumes view and the read-only volume inspection command. By explicit PO clarification, no replacement option or automatic cleanup is added; preservation behavior is unchanged.
- **Verification.** Source inspection only; no tests, installer or cleanup execution. Runtime verification remains pending under the no-tests instruction. Prior E.31 native passes do not qualify this message change.

## BUG-197 — Partial external deletion blocks preserved installation and default overwrite

- **Originating sprint** [E.31](PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman)
- **Item** PBI-136, partial-stack ownership, overwrite and cleanup reporting
- **Severity** high
- **Status** open — source correction implemented; verification not run by Product Owner instruction
- **Discovered** 2026-12-13, post-closure Product Owner execution

- **Symptom.** The PO partly deleted the original stack. Both preserved installation of another and plain default overwrite reported Ambiguous partial legacy lab; inspect canonical-name objects before cleanup. Read-only native ps showed apex-db still present without apex-ords. Earlier read-only inspection also found a labelled apex-another-data volume with no selected container; a later user run found the surviving apex-another-db-password native secret. The PO requested replacement of remaining owned resources and an enumeration of deleted versus already absent pieces.
- **Root cause.** Preservation inspected every stack, including an unrelated incomplete legacy default. Legacy recognition required all seven original objects even when a surviving pinned container's native topology provided ownership evidence. Occupied-target errors stopped at the first object, and cleanup did not enumerate previously removed pieces. The resource inspection was live; this was not stale download/password-cache data.
- **Fix.** Preservation scopes ownership inventory to its selected stack. Legacy recognition accepts the surviving pinned DB/ORDS image with the exact native mounts/network/secret references, allowing missing pieces while retaining metadata, foreign-consumer and identity checks. Names alone still do not authorize unlabelled orphan deletion. Added the explicitly PO-approved --preserve-existing --overwrite mode to replace only the chosen stack and its data; plain initialization keeps all-owned-stack replacement. Collision messages list all conflicting object kinds/names, distinguishing volumes and native secrets. Cleanup reports DELETED, ALREADY ABSENT and RETAINED for each expected resource, tolerates confirmed external absence, and rechecks native identity before removal. [Manual](progress/E.31/sprint_E.31_user_manual.md#partial-external-deletion-and-cleanup-enumeration).
- **Verification.** No tests, syntax/compile check, installer or cleanup run executed, as instructed. Focused routing/partial-ownership assertions are prepared but unrun. Required future checks: preserved new target alongside partial default, default partial overwrite, selected overwrite retaining other stacks, deleted/absent/retained enumeration, identity replacement and unanchored/foreign refusal. Do not apply previous E.31 native gate results to this changed source.

## BUG-198 — Cleanup stops at a container whose referenced network was deleted

- **Originating sprint** [E.31](PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman)
- **Item** PBI-136, native cleanup of a partially deleted stack
- **Severity** high
- **Status** open — script fallback implemented; tests not run by Product Owner instruction
- **Discovered** 2026-12-13, post-closure Product Owner execution

- **Symptom.** Replacement passed capacity admission and reported apex-ords already absent, but native stop of apex-db failed: unable to find network with name or ID apex-net: network not found. The container still referenced the externally deleted network. The PO explicitly requested force termination/removal and then clarified that the installer must perform it itself.
- **Root cause.** Cleanup treated every native stop failure as terminal and never attempted Podman's native force-removal path for an already selected, identity-verified container.
- **Fix.** Try graceful stop/removal using the immutable selected container ID. If that fails, re-inspect and verify the same native identity, report the native failure category, and invoke container rm --force --time 0 for that ID only. Verify absence before reporting DELETED and proceeding to the remaining resources. This does not force-remove volumes, delete unrelated containers or reset the VM.
- **Verification.** At the PO's explicit immediate-removal instruction, read-only inspect showed dff30a14db734f81261b6c96479dec295eb54e56944e21fbe5ede66b9a3b9807 already exited. A direct native container rm --force for that exact ID then returned success. That one-off authorized recovery is evidence that the native force operation can handle this container; it is not a test of the changed installer. The scripted fallback and its focused assertions remain unexecuted under the no-tests instruction.


## BUG-183 — A fresh E.29 run collides with an existing target

- **Item** PBI-129, CLI and VS Code initialization and restart
- **Status** fixed locally
- **Symptom and cause.** A new exercise folder still selects the same schema and app ID as the previous run. Initialization stops with ORA-20401 and the new folder has no connection.
- **Fix.** Allocate a free app ID and matching schema for each new run. Save the mapping and app URL in the run folder. Cleanup validates database, schema and app ownership for that run. [E.29 restart](progress/E.29/sprint_E.29_lesson.md#reopen-owning-exercise)
- **Verification.** On the local PDB containing the original app 829003, created app 829167 through the displayed setup, deployed baseline 1.1.4 and update 1.2.1 to it, and checked both button labels while app 829003 retained its baseline label. Cleanup removed the new target. Replayed the same start command after a failed SQLcl connection save and after a baseline deployment. The owning schema and app were removed before reprovisioning, and app 829003 remained present.


## BUG-184 — E.29 local preview points to an unpublished tag

- **Item** PBI-129, local CLI and VS Code checkout
- **Status** fixed locally
- **Symptom and cause.** The local preview displayed the future release tag. The clone stopped before setting the progress path, causing initialization to look for scripts at the filesystem root.
- **Fix.** The local page calls the checkout helper, which seeds an isolated checkout from the published tag and applies the current lab scripts. The hosted checkout block keeps the release pin. Initialization reports a missing progress path directly.
- **Verification.** Replayed checkout, all ten tool checks, initialization and scoped cleanup from an empty Bash session on local Podman.

## BUG-202 — E.29 password lookup assumes an uncreated setup checkout

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, CLI and VS Code baseline/update sign-in
- **Severity** medium
- **Status** fixed locally; publication verification pending
- **Discovered** 2026-12-13, Product Owner execution of lesson 3.3.0
- **Symptom.** The displayed LAB_USER password command fails with Python Errno 2 because `$HOME/apex-cicd-training-progress/scripts/apex-lab.py` is absent.
- **Cause.** The lesson's E.32 entry acquires `$HOME/foundation-setup`, but password lookup introduced a different assumed lab setup checkout.
- **Fix.** Reuse the E.32 FOUNDATION_CHECKOUT in both sign-in blocks; default to `$HOME/foundation-setup` only when unset/empty and preserve a custom selection. No lab reinstall or password reset is needed.
- **Verification.** Confirmed the existing E.32 checkout contains scripts/apex-lab.py and its native password --help subcommand executes. Both rendered-mode copy blocks and publication are checked in [the correction receipt](progress/E.29/tests/bug202-password-checkout.md). No password value is retrieved into tool output.


## BUG-203 — E.29 practice PR requires a check that does not trigger

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, practice receiving pull requests
- **Severity** high
- **Status** fixed
- **Discovered** 2026-12-13, Product Owner execution of PR #16
- **Symptom.** The required receiving-native result stays Expected with zero check runs on main-e29-xIdhzt.
- **Root cause.** Protection covers main-e29-* but the historical workflow's pull_request filter matches only main. The old tagged practice snapshots retain that workflow even after default main is updated.
- **Fix.** Add main-e29-* to the native workflow branch filter. Apply the one-line fix to PR #16's head, submit the shared-main update through protected PR #17, and supply fixed tag training/e29/practice-check-trigger-v1 for lesson heads from the old baseline. Keep required protections and the native job intact.
- **Verification.** actionlint passed. The new pull_request run for PR #16 executed and reported its real native mismatch (BUG-204). Shared-main PR #17 passed receiving-native and merged normally; the missing-trigger defect is fixed. [Full receipts](progress/E.29/tests/bug203-practice-ci.md).


## BUG-204 — E.29 practice source is merged before its native distribution is staged

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, receiving PR and native release ordering
- **Severity** high
- **Status** fixed locally; live lesson publication pending
- **Discovered** 2026-12-13, genuine receiving-native run after BUG-203 repair
- **Symptom.** PR #16 now runs its required check but native PROJECT verification returns Errors: 1, stageapex / apexinsrcmatchesdist: application f829001 under dist does not match src.
- **Root cause.** The exercise cherry-picks the Home source and merges its PR before staging the native distribution in Chapter 4. The required native verify checks source/distribution consistency before that merge.
- **Fix.** Run native stage/verify and commit generated distribution before PR creation. After the reviewed merge, release, commit native release metadata, and generate the artifact without an explicit second stage.
- **Verification.** PR #16 receiving-native passes after the generated distribution commit. A fresh mapped target accepted the 1.2.1 package from the checked merge candidate, changed the button, preserved history/configuration/entries and repeated with zero changesets; scoped cleanup passed. [Full receipts](progress/E.29/tests/bug204-staging-before-pr.md).

## BUG-205 — Native SQLcl installer XML is rejected for template whitespace

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, native staged distribution and receiving check
- **Severity** medium
- **Status** fixed
- **Symptom.** The staged PR #16 candidate failed Git diff --check on SQLcl-generated XML line-end spaces before reaching PROJECT verification.
- **Fix.** Preserve native output with a path-scoped Git whitespace attribute disabling only blank-at-eol for dist/releases/apex/**/*.xml. Retain all other source diagnostics and native checks. Immutable CI-support tag v2 supplies it to historical snapshots; protected main PR #18 passed and merged.
- **Verification.** PR #16 receiving-native run 49163357798 passes at head 3d305b963e402628d1b46204119fbd7674bb214f. [Staging evidence](progress/E.29/tests/bug204-staging-before-pr.md).

## BUG-206 — E.29 local entry runs repository discovery before cloning

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129, fresh learner entry in both modes
- **Severity** high
- **Status** fixed locally; fresh-home checks pass; live publication pending
- **Discovered** 2026-12-13, Product Owner execution from a fresh home-directory Bash terminal
- **Symptom.** The local HTML begins with E29_SOURCE_ROOT=$(git rev-parse --show-toplevel) and fails Not a git repository before acquiring the progress checkout.
- **Root cause.** A local-preview-only entry assumed the learner was already in the source repository; only the hosted version showed the actual initial clone.
- **Fix.** Use one shared clone-first block in local and hosted editions. Discover E29_PROGRESS only after cloning and entering the new checkout. Remove stale local-preview app shortcuts so a new run always uses its printed app URL.
- **Verification.** Fresh Bash from home and empty outside-repository directories must execute the exact rendered first block; no existing E29 variables or checkout are required. [Release qualification](progress/E.29/tests/bug204-staging-before-pr.md).
