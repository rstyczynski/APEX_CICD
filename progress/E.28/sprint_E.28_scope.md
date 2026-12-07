# E.28 working-plan snapshot

Read on 2026-12-07 from the current Product Owner working PLAN. This preserves the exact execution authority and test selection used for this checkpoint. The root [PLAN](../../PLAN.md) remains the lifecycle authority. Pre-existing unrelated lifecycle edits are preserved unstaged, and this snapshot does not claim the published root plan has incorporated them.

```markdown
## Sprint E.28 - Review partner SQL transfers through receiving pull requests

Status: Progress
Mode: YOLO
Test: unit, integration
Regression: unit, integration
Regression scope: foundation_partner_pr

Extend the E.27 guide with a receiving pull request for each SQL transfer. Start a short-lived branch from the receiver’s main, fetch the partner’s main and cherry-pick the selected commits onto that branch. Open a PR targeting the receiver’s main and identify the source SHAs and their corresponding changes. Demonstrate exactly one fix commit forward and multiple dependent commits in order back, leaving the unrelated change behind. Show the PR diff, receiving fixture checks and resulting merge on main.

Apply the test-and-review loop from the [Foundation PR model](docs/training/foundation-pr-model.png) to each receiving PR into `main`. The contributing developer runs the relevant tests and records the scenarios, results, environment and tested commit or artifact. The receiving maintainer reviews that evidence, and GitHub requires passing checks for the current merge candidate. Demonstrate one blocked merge and recovery on the same PR. When the contributor or the base branch changes the candidate, rerun the relevant checks and refresh review of the affected evidence before merging.

For the E.28 handover, continue the [E.27 and E.27.1 Foundation walkthrough](https://rstyczynski.github.io/APEX_CICD/repo_interchange/) with the same whitespace fix, three dependent name-length changes and excluded diagnostics. Produce one HTML manual with switchable CLI and VS Code instructions, shared checkpoints and evidence from the receiving PRs. Record the reviewed commits and resulting `main` revisions as the handoff to E.29. When the sprint’s walkthrough is ready, publish its own page on the existing GitHub Pages site and verify both mode links and any illustrated steps.

Backlog Items:

* PBI-131. Validate partner SQL transfers through receiving pull requests


```
