# E.28 checkpoint publication

The existing APEX_CICD GitHub Pages site uses the `gh-pages` branch and root path. The E.28 checkpoint has its own page, [CLI mode](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e28/?mode=cli) and [VS Code mode](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e28/?mode=vscode), plus a [published capture gallery](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e28/screenshots/index.html).

Initial publication commit: `f99f71e0e117726022c7ef8904964c8f455c8dca` on gh-pages. The actual browser loaded CLI mode and switched to VS Code while retaining the Prepare section and URL anchor; captures 10/11 preserve this. It is explicitly a checkpoint edition: both merges, reverse execution, enforced refusal/recovery and final handoff remain pending. Publication does not establish those missing functional outcomes.

The self-contained lesson embeds CSS, mode/copy controls and representative actual screenshots. The gallery uses local images and relative navigation; associated source evidence links resolve to the main repository. The public page includes only reviewed lesson text and capture assets. Chat source and private runtime data are not copied into Pages. The labs remain private pending the separate visibility/entitlement decision.

[Local manual](sprint_E.28_user_manual.html?mode=cli), [handover](sprint_E.28_handover.md), [gallery](screenshots/index.html) and [requirement audit](sprint_E.28_blockers.md) retain current scope. Republish the final lesson after the required actual receiving results exist; this checkpoint alone does not satisfy the completed-walkthrough requirement.

## Final checkpoint receipts

The graphical/capture update is `7a4d78788c4d0e4170c2b256d7c2aa0c3fb05933`; the readable CLI reframe is `88ca07a8abec605d5e540b1284c7e19a4ffbf614`. GitHub reports the Pages build for 88ca07a as built with no error. [Final HTTP/hash checks](tests/publication-final.json) verify the served lesson, gallery and reframed capture match the gh-pages source bytes. Both mode URLs also return 200. This supplements the actual browser mode observations.

Origin/main received normal merge `6a30d7e784a32cfc117715ef6c331cccb858222f`, verified by `git ls-remote`. The isolated publication worktree merged the newer user-authored origin commits. The only content conflict was two independent additions to E.27.1's audit; both were retained verbatim, removing only conflict markers. No prior sprint content was rewritten in the user's original working tree, and no force push occurred. A final archive/receipt follow-up is published after this verified merge.
