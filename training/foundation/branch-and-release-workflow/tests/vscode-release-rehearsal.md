# E.30 2.5.0 VS Code rehearsal

On 2026-12-11, a temporary Dark Modern VS Code profile was used for the E.30 PBI-130 walkthrough. E.27.1 and E.28 use [Git Graph and Record Origin](../../E.28/tests/vscode-forward-rehearsal.json). E.29 used the [built-in Source Control Graph and native amend editor](../../E.29/tests/vscode-graphical-replay.md). E.30 follows the E.29 pattern and uses VS Code's integrated browser for GitHub.

## Editor and Git

Cloned the public E.30 receiver through **Git: Clone**. Selected the `training/e30/standalone-baseline-v3` baseline, added the partner with **Git: Add Remote**, fetched its fixed tag through integrated Bash and opened the table and trigger in VS Code's Graph. The editor created the four practice branches, cherry-picked the selected source and amended its message through **COMMIT_EDITMSG**, **Commit** and **Save**.

The received commit `a033cfa` descends from the tagged baseline `baf48a1`. Its source trailer is `42a3394b4667f0beed9444b3d61986206f2b3a94`. Its complete diff adds `world_name_policy.sql` and modifies `world_entries_guard.sql`. The branch remained local. The **Publish Branch** capture shows the actual control before publication.

The GitHub screenshots show the previously completed protected [feature #16](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/16), [release #17](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/17), [main #18](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/18) and [return #19](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/19) PRs. Their files, merge states and the [main receiving check](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48798664350/job/150030469562) were captured anew inside the VS Code integrated browser. This replay used the prior hosted receipts for the PR mutations. [Original protected release replay](release-branch-build.md)

## Native replay

The standard E.30 target was occupied and its provisioning helper returned `ORA-20401`. The test used the same helper and approved visual target `E29_VISUAL` / `829004` with its own local saved connection and mapping. The prepared Mac lab used Java 21.0.12.1+1 and SQLcl 25.4.1.0, build 25.4.1.022.0618. The baseline applied 36 changesets.

The VS Code terminal staged and verified the historical release promotion at `3bbd068`. It froze and built a new example ZIP on the local rehearsal release branch. The VS Code editor showed the policy table ahead of the trigger in the generated XML. The deployment used the original checksum-matched ZIP approved in main PR #18, whose local release tag selected `a81e5ab`. The original artifact SHA-256 was `7b83448d76e289487a60ea5057b2c9bf20541fc01ccf61251cca559494b26920`. Its two changesets applied to the visual target. SQL reported that 80 characters were saved, 81 refused, `World` saved and `World!` refused. The test rows rolled back. Git confirmed that the approved tag is an ancestor of the returned develop branch. Cleanup reported `TUTORIAL_TARGET_REMOVED E29_VISUAL 829004` and the training folder closed.

## Acceptance boundary

This replay covers the editor path in FR-14 and the relevant Git and native behavior in FR-5/8 and NFR-5. The local lab rejected the authorized prepared `LAB_USER` credential. The shared APEX outcome images are the prior authenticated captures. A fresh authenticated APEX replay and live FR-15 publication remain pending. The recorded PR review uses a published example and does not establish a fresh authenticated GitHub UI merge.

## Local delivery checks

The static document check passed and all 42 displayed Bash blocks passed syntax checking. Headless Chrome opened the local edition and both staged Pages routes in each mode. It loaded all 47 new VS Code captures, kept them hidden in CLI mode, opened and closed the original-image viewer, copied the compact tag block, checked the legacy packaging anchor and read the 2.5.0 footer. A second visual-target preparation succeeded after cleanup, and the second removal reported the same owned-target marker.
