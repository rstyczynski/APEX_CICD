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

## BUG-69 — Concurrent greeting writers can associate another session’s row

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** open
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** Source inspection found that the legacy, bridge and Foundation writers select the table-wide maximum greeting ID after insert. A concurrent commit can change the selected row. The original finite replay passed. [Legacy writer](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/sprint-work/E.29/legacy-baseline.sql#L30) · [Bridge writer](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/sprint-work/E.29/bridge.sql#L25) · [Foundation writer](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/sprint-work/E.29/foundation-v2.sql#L41)
- **Fix and verification pending.** Return the generated key from the insert and exercise overlapping writers with distinct inputs on a fresh isolated fixture.

## BUG-70 — Native deployment accepts a directory without project metadata at preflight

- **Originating sprint** [E.29](PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app)
- **Item** PBI-129
- **Severity** high
- **Status** open
- **Discovered** 2026-12-08, post-closure validation
- **Symptom and cause.** Source inspection found that native.py checks the project version only when the metadata file exists. Missing metadata permits execution to proceed to credential lookup. [Native preflight](https://github.com/rstyczynski/APEX_CICD/blob/51a1327cb3142cca5fba2e1de77aafe88408c71a/sprint-work/E.29/native.py#L16)
- **Fix and verification pending.** Require metadata for deployment and verify refusal before connection on missing or incompatible input.

## Sprint bug logs

[E.1](progress/E.1/sprint_E.1_bugs.md) · [E.3](progress/E.3/sprint_E.3_bugs.md) · [E.6](progress/E.6/sprint_E.6_bugs.md) · [E.12](progress/E.12/sprint_E.12_bugs.md) · [E.13](progress/E.13/sprint_E.13_bugs.md) · [E.14](progress/E.14/sprint_E.14_bugs.md) · [E.15](progress/E.15/sprint_E.15_bugs.md) · [E.16](progress/E.16/sprint_E.16_bugs.md) · [E.17](progress/E.17/sprint_E.17_bugs.md) · [E.18](progress/E.18/sprint_E.18_bugs.md) · [E.19](progress/E.19/sprint_E.19_bugs.md) · [E.20](progress/E.20/sprint_E.20_bugs.md) · [E.21](progress/E.21/sprint_E.21_bugs.md) · [E.22](progress/E.22/sprint_E.22_bugs.md) · [E.24](progress/E.24/sprint_E.24_bugs.md)
