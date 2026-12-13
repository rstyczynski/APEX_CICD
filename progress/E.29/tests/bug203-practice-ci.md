# E.29 practice receiving check correction

BUG-203 / PBI-129, FR-8/11/13/14/21 and NFR-3/5/6. [Tutorial checklist](../../../docs/tutorial-quality-guide.md#release-checklist) · [Lesson](../sprint_E.29_lesson.md#version-history).

PR #16 initially had head fe3e1ce71c2e53edfb1079026fdc1ecab4c66a95, base main-e29-xIdhzt at cbca1452d3fb58f43bb0435e6cacc82d4f2c4f11, zero check runs and a required receiving-native context. The live workflow filtered pull_request to main only; branch protection also covers main-e29-*.

The only workflow change is branches: [main, 'main-e29-*']. actionlint passed. The receiving-native job, SQLcl release/build/download checksum, Oracle service, native PROJECT verify, error detection, evidence upload and cleanup are unchanged. GitHub Actions remains responsible for triggering and execution; no synthetic status or bypass is introduced.

Receiver fix commit 92fa721 is published at immutable tag training/e29/practice-check-trigger-v1 and maintenance branch fix-e29-practice-check-trigger. It was cherry-picked onto PR #16 as 0bc7c9147ec298519fc1bf17580df5f7ac754d19 through an ordinary fast-forward push. The parent is the prior head; its diff changes only the workflow filter, preserving the APEX files. Native run [49161525216](https://github.com/rstyczynski/APEX_CICD_E.29/actions/runs/49161525216) starts from a genuine pull_request event on that practice branch. [Maintenance PR #17](https://github.com/rstyczynski/APEX_CICD_E.29/pull/17) qualifies the retained main route before protected integration.

The lesson now applies the pinned one-commit workflow repair to heads based on the immutable historical app baseline and waits for the real check before merging. This avoids rewriting published app tags or weakening protection. No application deployment or schema operation is part of this source/trigger correction; the actual Actions job owns its disposable Oracle validation. Final run conclusions and shared-main integration are recorded below when observed.

## Native results

**Passed: shared-main route.** PR #17 run 49161533758 succeeded with native PROJECT Errors: 0. Normal protected merge completed as 47304526cf2545d29abfec2aa7366329a9afb5a8. The live main workflow now matches main and main-e29-*.

**Passed: practice trigger and negative enforcement.** PR #16's pull_request run 49161525216 actually executed the complete job at head 0bc7c9147ec298519fc1bf17580df5f7ac754d19. It correctly failed native PROJECT verification with Errors: 1: stageapex / apexinsrcmatchesdist reports APEX application f829001 differs between dist and src. Its prior two-file Home source change has not been staged into distribution. This is BUG-204, distinct from the repaired missing-trigger defect. No protection or error gate was weakened and PR #16 remains unmerged. [Run receipt](bug203/pr16-run.json) · [Native log](bug203/pr16/native-verify.log) · [Passing main receipt](bug203/pr17-run.json) · [Passing native log](bug203/pr17/native-verify.log) · [Protected merge](bug203/shared-main-merge.json).

**Passed: old-snapshot repair.** In an isolated worktree at the exact 1.1.4 tag commit, fetched and cherry-picked training/e29/practice-check-trigger-v1. actionlint passed. The only changed file is receiving.yml and its only changed bytes add the practice-branch pattern; src, dist and project metadata are unchanged. [Receipt](bug203/fresh-tag-application.json).

**Publication limit.** The source lesson is a labeled unpublished 3.3.2 draft with the pinned correction step for future practice heads. Do not publish it as a working end-to-end edition until the native stage/verify/merge ordering behind BUG-204 is resolved and the affected flow replayed. The current task fixes triggering and preserves real verification outcomes; it does not silently stage or alter the Product Owner's application/distribution candidate. No Pages push is part of this CI correction.
