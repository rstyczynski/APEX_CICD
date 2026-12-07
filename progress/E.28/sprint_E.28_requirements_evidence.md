# E.28 requirement-to-evidence checklist

## Authority and current state

The [E.28 plan](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) assigns [PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests). The Product Owner's execution request authorizes activation, YOLO execution, sprint repositories, commits and final publication. E.28 is Progress/YOLO and PBI-131 is under construction. No delivery or closure is claimed. See [activation history](sprint_E.28_activation.md) and [accessible conversation](chat/index.md).

## Mandatory acceptance

- [ ] R1 — Forward exactly one whitespace SQL fix from Foundation 1.x to 2.x through a receiving branch based on receiver main and a PR targeting receiver main. Identify source SHA and proposed diff. Authority: PBI-131 and E.28 plan. Required evidence: starting main, branch ancestry, source-to-receiver mapping, PR diff and merge.
- [ ] R2 — Reverse the same three dependent name-length changes in prerequisite order through a receiving PR to Foundation 1.x main. Exclude diagnostics. Authority: PBI-131 and E.28 plan's continuation paragraph. Required evidence: ordered source/receiver mapping, exact diff and diagnostic absence.
- [ ] R3 — Trace both merges to passing receiving fixture checks. Authority: PBI-131 Test and the PR model in the [E.28 plan](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests). Required evidence includes the developer's Oracle test scenarios, results, environment and tested commit or artifact, the receiver's review, native GitHub check runs for the current candidate, and the resulting main revisions. Show one blocked merge and recovery on the same PR, with relevant checks and review refreshed if the candidate changes.
- [ ] R4 — Produce one switchable CLI/VS Code HTML manual with shared checkpoints and receiving PR evidence; record reviewed commits and resulting main revisions for E.29. Authority: E.28 handover paragraph. Verify both instructional paths and illustrated actions.
- [ ] R5 — Publish the sprint page on the existing GitHub Pages site and verify both mode links. Authority: E.28 handover paragraph. Local rendering alone cannot prove publication.
- [ ] R6 — Execute unit and integration new-code and regression gates. Authority: E.28 Test/Regression fields; exact selectors and coverage partition are recorded in the accepted [design](sprint_E.28_design.md). Historical passes do not attest a new candidate.
- [ ] R7 — Capture major UI starting/action/outcome/error states, with readable application-only images and linked evidence index/gallery. Authority: execution request. Gallery must work offline with thumbnails, previous/next and full-resolution links. No mock images qualify.
- [ ] R8 — Demonstrate the increment and prepare/inspect the handover presentation, documentation and audits. Authority: execution request and local RUP P8/P9. No acceptance or Product Owner reaction may be invented.
- [ ] R9 — Refresh timestamped readable conversation/tool archives with native structured source and explicit coverage limits. Authority: execution request. [Archive index](chat/index.md) records current accessible coverage; later messages require another snapshot.
- [ ] R10 — Scoped local commits, final push to origin APEX_CICD and truthful recorded closure. Authority: execution request and sprint close procedure. Closure remains unavailable until required outcomes pass.

## Implementation choices, not additional acceptance requirements

Use sprint-owned companion repositories to preserve E.27's accepted histories. Names, receiving branches and native merge strategy are recorded in the accepted [design](sprint_E.28_design.md). Git owns selection/history; GitHub Actions owns visible checks/dependencies; Oracle executes SQL fixture checks. This SQL simulation does not imply a SQLcl PROJECT release or an APEX deployment. E.29 owns the subsequent application transfer.

## Historical preparatory observations

These observations describe initial discovery before implementation; current identities and database checks are recorded below and in the test records.

Retained E.27 Git bundles clone successfully into disposable `.local-apex/E.28/preflight/`. Forward source is `1c12d620f2263e3962493669cd31bd6c1ff5e966`. Reverse sources are `fee54cf54c91240186d4ca5923de02922ad5246c`, `83c6bfbaa1bebf6943be953df62397d5910aa17c`, and `a2df0c83fd6cee92fa245895c0a7aedb0d9175f6`; excluded diagnostic source is `874ab1719dfc288a5440eedb8edf1b6d6786f972`. These values were inspected in actual bundle history, cross-checked against the [historical transfer map](../E.27/tests/transfer-map.json). At initial discovery, remote main resolved to `303ab08f0ffe2b8447e635673191507d7befa430` for 1.x and `a2df0c83fd6cee92fa245895c0a7aedb0d9175f6` for 2.x. This is baseline discovery only, not a fresh transfer. Exact corrected baseline probes and container observations are retained in [preflight output](tests/preflight.log).

The named Podman connection `apex-cicd` reports `apex-db` running. The default Podman connection refuses its socket; the named project connection is the supported alternative and succeeds. No database state has been changed. The authorized private [E.28 repository](https://github.com/rstyczynski/APEX_CICD_E.28) has been created; it remains empty pending activation/design. Incorrect unprefixed tag probes returned 404; the recorded baseline tag names are `v1.1.0` and `v2.0.0`.

## Current verified checkpoint

R1/R3 partially verified: [forward PR #1](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1) contains exactly one original patch, one attributed receiving commit and one SQL-file change. Local Oracle and hosted pull_request/dispatch checks pass. No merge is claimed. [Tests](sprint_E.28_tests.md) separate the A2 pass and independent regression feedback from the pending full gate sequence.

R4/R7 partially verified: the single offline [manual](sprint_E.28_user_manual.html?mode=cli) switches both modes at a shared section after a browser-observed navigation defect was repaired. Four CLI command blocks were replayed successfully in a disposable documentation clone. Actual GitHub and VS Code source views were inspected, and the forward graphical branch/checkout/cherry-pick was replayed on a separate local rehearsal branch. The reverse receiving path remains pending. [Gallery](screenshots/index.html) has actual window captures, thumbnail navigation, previous/next and full-resolution links.

R8 has a locally rendered, inspected checkpoint [deck](sprint_E.28_increment_demo.pptx) and [walkthrough](sprint_E.28_increment_demo.md). These do not replace the unfinished full live handover. R9 has fresh accessible native snapshots with coverage limits. R10 has scoped setup/design commits and further resumable work; PLAN remains Progress.

The [remaining-requirement audit](sprint_E.28_blockers.md) traces every open group to its authority, observed failure, supported alternatives and exact external change. GitHub refuses private required-check enforcement on this account plan. The earlier account restriction was resolved externally: both labs now report public and strict native protection is configured, as recorded in the audit. Receiving execution has resumed. No acceptance box is marked complete while a constituent required outcome is missing.
