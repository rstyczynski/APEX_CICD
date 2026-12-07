# Review Foundation transfers through receiving PRs

This lesson continues the [E.27 and E.27.1 partner transfers](https://rstyczynski.github.io/APEX_CICD/repo_interchange/). You will review the same whitespace correction and ordered name-length changes through receiving PRs into `main`. [PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) and the [E.28 plan](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) own the requirements. The [design](sprint_E.28_design.md) owns the implementation choices.

**Current execution checkpoint:** the forward PR and Oracle checks exist. Native required-check enforcement is awaiting an account-plan or repository-visibility decision. Both receiving merges, reverse execution, blocked-merge recovery and final handoff remain pending. Instructions for those stages describe the intended continuation and do not claim execution.

Use the mode selector to switch between CLI and VS Code at shared checkpoints. Start at [CLI mode](sprint_E.28_user_manual.html?mode=cli) or [VS Code mode](sprint_E.28_user_manual.html?mode=vscode). The [presentation walkthrough](sprint_E.28_increment_demo.md), [gallery](screenshots/index.html), [acceptance checklist](sprint_E.28_requirements_evidence.md), [test record](sprint_E.28_tests.md) and [handover](sprint_E.28_handover.md) distinguish observed results from remaining work.

## 1. Prepare the receiving repositories

Use Git, authenticated GitHub CLI and VS Code with the `code` command and Git Graph extension available. Use a separate training window with only these synthetic SQL fixtures. The existing Oracle container is needed only for local qualification. GitHub Actions starts its own Oracle service. No APEX deployment or SQLcl PROJECT release occurs here.

The 1.x repository is [APEX_CICD_E.28](https://github.com/rstyczynski/APEX_CICD_E.28). The 2.x repository is [APEX_CICD_E.28_Foundation_2x](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x). Prepared receiver bases are `42cf951` and `82b4c07`, respectively. These include the native receiving workflow and assertions. Avoid already-transferred E.27 tips when replaying the lesson.

::: {.cli}

### Acquire the exact starting state

Run in the project checkout. These commands create disposable clones for this exercise, then inspect the recorded receiver base. Choose a new empty directory for a fresh repeat.

```bash
E28_ROOT=$(git rev-parse --show-toplevel)
mkdir -p "$E28_ROOT/.local-apex/E.28/lesson"
git clone https://github.com/rstyczynski/APEX_CICD_E.28.git "$E28_ROOT/.local-apex/E.28/lesson/1x"
git clone https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x.git "$E28_ROOT/.local-apex/E.28/lesson/2x"
cd "$E28_ROOT/.local-apex/E.28/lesson/2x"
git show --stat 82b4c07
```

:::

::: {.vscode}

### Open the isolated training folder

Open a new VS Code window. Use **Git: Clone** from the Command Palette for each repository URL above and choose a disposable exercise folder. Open the 2.x clone in the isolated window. Close unrelated tabs and inspect the window before taking a capture. In Git Graph inspect commit `82b4c07`, the receiving main baseline. For a replay after the actual merge, create an exercise branch at that exact baseline, without resetting the published main branch.

:::

**Checkpoint:** fetching and browsing a partner history do not apply it to the receiving main. Each transfer must start a receiving branch from the intended receiving main baseline.

## 2. Receive the single whitespace fix

The source commit is `1c12d620f2263e3962493669cd31bd6c1ff5e966`. Its entire SQL change replaces the return expression with `return 'Hello '||trim(p_name);`. The complete resulting formatter is:

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||trim(p_name);
end;
/
```

This function formats a value without inserting rows. It is installed only by the explicit fixture installer in a fresh test schema.

::: {.cli}

### Select the source commit with native Git

In the receiving 2.x clone, add the named partner remote, fetch its main, start the receiving branch at its baseline and cherry-pick only the whitespace correction. The `-x` option records the source commit in the receiving commit message.

```bash
git remote add partner https://github.com/rstyczynski/APEX_CICD_E.28.git
git fetch partner main
git switch -c receive/trim-name 82b4c07
git cherry-pick -x 1c12d620f2263e3962493669cd31bd6c1ff5e966
git diff 82b4c07 HEAD -- sql
git log --format=full 82b4c07..HEAD
```

To inspect the already-open sprint PR without creating a duplicate:

```bash
gh pr view 1 --repo rstyczynski/APEX_CICD_E.28_Foundation_2x
gh pr diff 1 --repo rstyczynski/APEX_CICD_E.28_Foundation_2x
gh pr checks 1 --repo rstyczynski/APEX_CICD_E.28_Foundation_2x
```

:::

::: {.vscode}

### Select the source commit in Git Graph

In Git Graph, add the 1.x repository as remote **partner**, enable fetching, and fetch its main. At the prepared 2.x receiving main baseline, choose **Create Branch**, name it `receive/trim-name`, and check it out. Select source `1c12d62`, choose **Cherry Pick**, enable **Record Origin**, leave **No Commit** unchecked and confirm. Inspect the receiving commit's message and file diff. Publish the branch through Source Control when performing a fresh exercise. Open the [actual sprint PR](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1) in GitHub and inspect **Files changed**.

The forward branch-creation/checkout and one selected cherry-pick were replayed in the actual Git Graph UI using local branch `rehearsal/trim-name-vscode`, preserving the existing PR branch. The partner remote/history was prepared by the CLI lesson. [Rehearsal receipt](tests/vscode-forward-rehearsal.json) verifies one commit, original-source trailer, exact formatter equality and unchanged receiver main. The actual PR diff and native check were inspected in the browser.

:::

**Checkpoint:** the actual sprint PR contains exactly one receiving commit, `83ae48a`, and only `sql/format_message.sql` changes. Its `-x` trailer names the source fix. Receiver main remains unchanged until the PR merge. [Actual diff capture](screenshots/02-forward-pr-exact-diff.png) and [PR record](tests/forward-pr-initial.json) support that observation.

![Actual forward PR diff. Exactly one formatter return expression changes. Evidence: initial forward PR record and capture 02.](screenshots/02-forward-pr-exact-diff.png)

![Actual Git Graph selection of the one source commit with Record Origin enabled and No Commit disabled. Capture 14 and the rehearsal receipt preserve the operation.](screenshots/14-vscode-cherry-pick-record-origin.png)

## 3. Test, review, block and recover on the same PR

The developer records scenarios, environment, exact tested source or artifact and observed results before the maintainer reviews. Oracle checks cover valid installed objects, a normal greeting, rollback on injected save failure, retained greeting/configuration, 2.x history/detail creation, invalid-template refusal and whitespace trimming. The independent [developer log](tests/forward-developer.log) passes these contracts in a fresh unique schema. Cleanup drops that schema and removes its owned temporary files.

The workflow runs a fresh Oracle Free service and checks out GitHub's temporary merge candidate. The [hosted execution log](tests/forward-hosted-initial.log) records the actual candidate, while GitHub associates the check with the head SHA. These are distinct identities and both matter. The receiving maintainer reviews the candidate diff and both evidence sets. This lab uses Codex's delegated developer and maintainer responsibilities on one account, with no claim of independent-person approval.

::: {.cli}

### Inspect native check evidence

```bash
gh run view 47925296012 --repo rstyczynski/APEX_CICD_E.28_Foundation_2x --log
gh api repos/rstyczynski/APEX_CICD_E.28_Foundation_2x/pulls/1 --jq '{base:.base.sha,head:.head.sha,candidate:.merge_commit_sha,mergeable_state}'
```

:::

::: {.vscode}

### Inspect the receiving review in GitHub

From the receiving PR open **Checks**, select **receiving-fixture**, and inspect the recorded candidate and Oracle execution. Return to **Overview** and read the developer scenarios and maintainer review. Inspect the merge section to determine whether GitHub permits the current candidate. A green check alone does not establish that the account enforces it.

:::

**Checkpoint:** initial hosted receiving-fixture passed on candidate `2b49ed74ba3894aa7b224fe1638673ea589854bf`. Required-check protection and the alternative ruleset both returned HTTP 403 on the private repository. Enabling GitHub Pro or approved public visibility is required before the native blocked-merge/recovery demonstration can continue. Keep the same PR open. After the head or base changes, run the relevant checks again and refresh review against the new identities. Do not merge using an administrator bypass or a scripted replacement for the native gate.

## 4. Receive the ordered dependent changes back

**Pending execution:** after the forward receiving merge, the 2.x source development replays the original three name-length commits with the unrelated diagnostic change between the first and second. The receiving 1.x branch must cherry-pick only the three selected source commits, preserving prerequisite order. New source SHAs will be recorded from actual development before this section becomes executable.

The original selections are `fee54cf54c91240186d4ca5923de02922ad5246c` (define greeting limit), `83c6bfbaa1bebf6943be953df62397d5910aa17c` (use greeting limit), and `a2df0c83fd6cee92fa245895c0a7aedb0d9175f6` (install prerequisite first). Exclude original diagnostic `874ab1719dfc288a5440eedb8edf1b6d6786f972` and its replayed counterpart. The [E.27 lesson](https://rstyczynski.github.io/APEX_CICD/repo_interchange/) explains the complete SQL source and dependency.

::: {.cli}

### Intended continuation

Fetch the completed 2.x source main into the 1.x clone as partner. Create `receive/name-limit` from the 1.x receiving main. Use `git cherry-pick -x` with the three *actual replayed source SHAs* in prerequisite order. Inspect the complete diff, create a PR targeting main, run the developer's Oracle scenarios and review the current candidate's required check. These steps remain pending and no placeholder hashes are presented as executable commands.

:::

::: {.vscode}

### Intended graphical continuation

In 1.x Git Graph add/fetch 2.x as partner and create `receive/name-limit` at receiving main. Cherry-pick each actual selected source commit in order with **Record Origin**. Skip diagnostics. Inspect the branch diff and the PR **Files changed** view. Review Oracle checks before merge. Direct graphical replay remains pending.

:::

**Checkpoint:** require exactly three receiving commits, all source trailers, dependency-correct installer order, preserved 1.x API, no diagnostic file and passing receiver contracts. Check 80-character acceptance and 81-character rejection as well as common/line/whitespace behavior. No reverse result is claimed yet.

## 5. Handoff and recovery

For each completed PR, record receiver base, source order, receiving head, tested merge candidate, successful check/run, reviewed revision and resulting main merge SHA. E.29 must use these actual main revisions. This checkpoint has no merge handoff yet.

If a cherry-pick conflicts, inspect the conflicting file and use **Abort Cherry Pick** in Git Graph or `git cherry-pick --abort` to restore the branch's preceding state. A dependent-first selection is refused by the real-Git test. If a fixture fails, keep main unchanged, repair the candidate or its prerequisite, rerun the affected tests on the same PR and refresh review. A failed gate does not justify removing its assertion. Disposable local clones may be recreated in a new directory without changing the published history.

The [acceptance checklist](sprint_E.28_requirements_evidence.md), [handover](sprint_E.28_handover.md), [gallery](screenshots/index.html) and [chat archive](chat/index.html) preserve the state needed to resume. Exact release/deployment behavior belongs to E.29 and E.30.
