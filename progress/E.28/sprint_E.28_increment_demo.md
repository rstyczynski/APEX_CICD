# E.28 receiving PR demonstration

## Goal and preparation

[PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) delivers review of one whitespace correction from 1.x to 2.x and three dependent changes back, excluding diagnostics. The [plan](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) additionally requires the developer/maintainer test-and-review loop and an enforced refused merge with recovery on the same PR. The matching [15-slide deck](sprint_E.28_increment_demo.pptx) supports this live journey. [Manual](sprint_E.28_user_manual.html?mode=cli), [gallery](screenshots/index.html), [tests](sprint_E.28_tests.md) and [handover](sprint_E.28_handover.md) own operating steps, observations and limits.

Use authenticated GitHub CLI, Git, an isolated Chrome/VS Code training window and the code command on PATH. Local Oracle reruns require the prepared named Podman connection apex-cicd. Replaying a historical selection uses a new disposable clone and its exact pre-transfer base, preserving published main. The complete SQL source and script explanations precede use in the manual and test record. No production application or SQLcl PROJECT processing occurs here.

## 1. Scope and native tools, slides 1–4

Show the single manual and its shared chapter/mode selector. Explain the boundary: Git owns history and patch selection, GitHub owns PR review and visible Actions checks with native required-check enforcement, Oracle executes SQL assertions. E.29 owns the APEX transfer/deployment; E.30 owns the broader branch and release workflow. The SRS and production SQLcl compatibility requirements remain intact.

## 2. Forward receiving PR, slides 5–9

Open [forward Files changed](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1/changes). Inspect main as target, one commit and one SQL-file change. Read the actual return expression before/after. Input ` World ` becomes `Hello World`. Open Commits and show the source trailer for `training/e28/trim`. Captures 02 and 12–15 preserve the actual diff and separate graphical branch/checkout/cherry-pick rehearsal.

### Explain native read commands

These commands inspect the actual PR and its commits without creating a duplicate. Run at the checkout root. Expected: one formatter return change and a source trailer naming the full original whitespace fix. They were executed during the sprint and final manual rehearsal.

```bash
cd "$(git rev-parse --show-toplevel)"
gh pr diff 1 --repo rstyczynski/APEX_CICD_E.28_Foundation_2x
gh api repos/rstyczynski/APEX_CICD_E.28_Foundation_2x/pulls/1/commits --jq '.[] | {sha,message:.commit.message}'
```

Open Checks and the recorded developer/receiving review. Distinguish the [forward receiving PR head](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1) from the temporary merge candidate recorded in [the recovered checks](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/actions/runs/47932644630). The successful recovered native run is 47932644630. Oracle checks cover valid objects, ordinary and whitespace formatting, rollback after injected failure, retained configuration/data, 2.x history/detail creation and invalid-template refusal. Local and hosted fixtures supply separate execution evidence. Same-account delegated roles do not imply independent-person approval.

## 3. Native merge enforcement, slides 10–11

Show [failed run 47932151921](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/actions/runs/47932151921), [HTTP 405 refusal](tests/forward-blocked-merge.log), capture 17 and the same PR's recovery and merged state, captures 18–19. The deliberate rtrim candidate left leading whitespace and failed Oracle with ORA-20210. Main did not advance. The contributor restored the exact original patch, reran relevant checks and the maintainer refreshed review before merge through [the forward receiving PR](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1).

The failure and recovery were actually exercised earlier on this same PR and preserved at execution time. Showing those records now is a retrospective of the actual live exercise; it does not pretend a merged PR can fail merging again. Both labs became public through an external change, resolving the earlier private-plan restriction. Native strict required checks include administrators; no bypass or replacement scheduler was used.

## 4. Reverse transfer and handoff, slides 12–14

Open [reverse PR](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1). Show three ordered commits, three SQL files and absence of diagnostics. Select `training/e28/limit` to define greeting_limit, `training/e28/formatter` to call it and `training/e28/install` to install the prerequisite first. Leave diagnostics on 2.x. The source preparation enters 2.x main through [source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2). Captures 20–22 show the receiving diff, checks and merged [reverse PR](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1). Captures 23–25 show the complete separate graphical replay, independently tree-equal to the real PR.

Inspect reverse developer and maintainer evidence, passing native run 47933490524 and the tested candidate from the reverse PR. Verify 80 characters pass, 81 fail with -20106 and the 1.x API remains compatible. [Transfer receipt](tests/transfers.json) records full identities. All final gates pass in order: A2 1/0, A3 1/0, B2 4/0, B3 2/0 tests/failed. Real Oracle bridge and window regressions remain distinct from synthetic assertion checks.

## 5. Inspect delivered materials and invite questions, slide 15

Show both offline/published manual modes, the shared reverse chapter, actual gallery thumbnail/previous/next/full-resolution navigation and readable archive conversation/tool separation. For the E.29 handoff, use the merged [1.x receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1), [2.x receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1), and [2.x source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2). The reader chooses the revision appropriate to the next scenario explicitly.

The user may ask for a repeat or inspect any result. Record actual feedback when supplied. YOLO execution permits delegated technical/documentation approval; it does not supply an observed human reaction. [Chat index](chat/index.html) records accessible chronological coverage and limitations.
