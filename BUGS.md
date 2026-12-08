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
