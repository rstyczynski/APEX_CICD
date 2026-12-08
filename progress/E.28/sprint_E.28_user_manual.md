# Review Foundation transfers through receiving PRs

This lesson continues the [E.27 and E.27.1 partner transfers](https://rstyczynski.github.io/APEX_CICD/repo_interchange/). You will review the same whitespace correction and ordered name-length changes through receiving PRs into `main`. [PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) and the [E.28 plan](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) own the requirements. The [design](sprint_E.28_design.md) owns the implementation choices.

**Verified receiving workflow:** forward PR #1 merged after a real failed Oracle check, native merge refusal and recovery on the same PR. The reverse PR selects the three dependent changes and excludes diagnostics. Exact current identities and final qualification are recorded in the [transfer receipt](tests/transfers.json). The historical private-repository restriction was resolved externally when both synthetic labs became public; native strict checks now include administrators.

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
git fetch --no-tags origin tag training/e28/trim-base
git show --stat training/e28/trim-base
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
git fetch --no-tags partner main
git fetch --no-tags partner tag training/e28/trim
git switch -c receive/trim-name training/e28/trim-base
git cherry-pick -x training/e28/trim
git diff training/e28/trim-base HEAD -- sql
git log --format=full training/e28/trim-base..HEAD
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

**Checkpoint:** the initial sprint PR contained receiving commit `83ae48a`. The deliberate failure and recovery replaced that candidate with one final receiving commit, `05f4d9e`, and only `sql/format_message.sql` changes. Its `-x` trailer names the source fix. Receiver main remains unchanged until the PR merge. [Actual diff capture](screenshots/02-forward-pr-exact-diff.png) and [PR record](tests/forward-pr-initial.json) support that observation.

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

**Checkpoint:** initial candidate `2b49ed7` passed, but the private account could not enforce checks. After both labs became public through an external change, strict native protection enabled. On this same PR, head `4d4d2ca` deliberately used `rtrim`, leaving leading whitespace. Local and hosted run `47932151921` failed with ORA-20210. An actual native merge request returned HTTP 405, “Required status check receiving-fixture is failing.” Main remained unchanged. [Refusal record](tests/forward-blocked-merge.log) and [failed UI](screenshots/17-native-failed-check-merge-disabled.png) preserve both boundaries.

The contributor restored the exact original patch as head `05f4d9e2343efb290bf13677d745874e462dc120`. Local checks passed again. Native run `47932644630` passed on candidate `010e0c988b085c7ca82f67fa8d3d7dae8682d133`. The maintainer refreshed review of those identities, source attribution and exact one-file scope before native merge. Resulting 2.x main: `6e5e7df1081daec31c39366f269b23051a4ab051`. No bypass occurred. [Recovered developer results](tests/forward-recovered-developer.log), [hosted results](tests/forward-recovered-hosted.log) and [merged PR](tests/forward-pr-merged.json) preserve the result.

![A real failing required check disables merge on the same forward PR. Capture 17 and the HTTP 405 record establish failure behavior.](screenshots/17-native-failed-check-merge-disabled.png)

![The restored candidate passes and native GitHub offers merge. Capture 18 precedes the merge outcome in capture 19.](screenshots/18-forward-recovered-ready-to-merge.png)

## 4. Receive the ordered dependent changes back

The 2.x source development replays the original three name-length commits with diagnostics between the first and second. Its protected main receives this preparation through [source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2). The [source map](tests/reverse-source-map.json) preserves full original and replayed identities.

1. Original `fee54cf54c91240186d4ca5923de02922ad5246c` becomes `764d39bc413dd901f955ef066b2868b3822c132b`: define the shared limit.
2. Original `83c6bfbaa1bebf6943be953df62397d5910aa17c` becomes `3c5a59155577d977d88b34c79af979eb3bef5ae9`: call the limit from the formatter.
3. Original `a2df0c83fd6cee92fa245895c0a7aedb0d9175f6` becomes `ad8c8f85eb05813613a82d453bae71dc3816e1bb`: install the prerequisite first.

Exclude `d362f84f6eb89232fb70494b8b992c128ccedcb6`, the replay of original diagnostic `874ab1719dfc288a5440eedb8edf1b6d6786f972`.

### Explain the SQL dependency

The new function supplies the 80-character limit. The formatter checks the trimmed name before returning its greeting. The installer must compile the new function before compiling its caller. These changes do not alter the 1.x API or install diagnostics. Complete affected SQL follows.

```sql
create or replace function greeting_limit return number is
begin
return 80;
end;
/
```

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/
```

```sql
@@tables.sql
@@greeting_limit.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

::: {.cli}

### Select the actual partner commits in order

Run in the 1.x exercise clone from section 1. This starts at the pre-transfer receiver main, fetches partner main and selects exactly the three mapped commits with source trailers. For historical replay the fixed base avoids applying changes a second time to current main.

```bash
cd "$E28_ROOT/.local-apex/E.28/lesson/1x"
git remote add partner https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x.git
git fetch --no-tags partner main
git fetch --no-tags partner tag training/e28/limit tag training/e28/formatter tag training/e28/install
git switch -c receive/name-limit training/e28/limit-base
git cherry-pick -x training/e28/limit training/e28/formatter training/e28/install
git log --reverse --format=full training/e28/limit-base..HEAD
git diff training/e28/limit-base HEAD -- sql
gh pr view 1 --repo rstyczynski/APEX_CICD_E.28
gh pr diff 1 --repo rstyczynski/APEX_CICD_E.28
gh pr checks 1 --repo rstyczynski/APEX_CICD_E.28
```

:::

::: {.vscode}

### Select the dependent commits in Git Graph

Open the 1.x exercise folder. Add and fetch 2.x as **partner** through Git Graph. At `42cf951` choose **Create Branch**, name a new exercise branch and check it out. Select `764d39b`, choose **Cherry Pick**, enable **Record Origin** and confirm. Repeat for `3c5a591`, then `ad8c8f8`. Skip `d362f84`. Inspect all three receiving commits and their trailers. Confirm that install.sql includes greeting_limit.sql before format_message.sql. Open the [actual reverse PR](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1), inspect **Commits**, **Files changed**, **Checks** and the receiving review. Use the same Git Graph controls illustrated in forward captures 12–15. The receiving PR diff and native merge were directly inspected and captured. The complete three-pick graphical replay on `rehearsal/name-limit-vscode` produced the same tree as the actual PR while preserving local main. The [independent rehearsal receipt](tests/vscode-reverse-rehearsal.json) and captures 23–25 record that separate replay.

:::

**Checkpoint:** the reverse receiving commits are `4a8412f`, `d63c768`, `f9a68cb`, in that order. Exactly three SQL files change. No diagnostics enter 1.x. The [developer log](tests/reverse-developer.log) passes common, 1.x and transfer contracts, including 80-character acceptance and 81-character refusal, in an isolated Oracle schema with cleanup. Check the [final transfer receipt](tests/transfers.json) and [test record](sprint_E.28_tests.md) for merged identities and independent qualification.

![Actual reverse PR shows three commits and three SQL files. Diagnostics are absent. Capture 20 supports the diff review.](screenshots/20-reverse-pr-three-files.png)

![Three graphical receiving picks preserve dependency order and leave diagnostics on partner history. Capture 25 and the rehearsal receipt establish the resulting tree.](screenshots/25-vscode-reverse-three-picks.png)

## 5. Handoff and recovery

For each completed PR, record receiver base, source order, receiving head, tested merge candidate, successful check/run, reviewed revision and resulting main merge SHA. E.29 must use these actual main revisions. The [transfer receipt](tests/transfers.json) is the authoritative execution handoff: it preserves both exact receiving merges, reviewed heads and tested candidates. The 2.x source-development merge is a subsequent main descendant and must be distinguished from the forward receiving merge. E.29 must select the revision appropriate to its scenario explicitly.

If a cherry-pick conflicts, inspect the conflicting file and use **Abort Cherry Pick** in Git Graph or `git cherry-pick --abort` to restore the branch's preceding state. A dependent-first selection is refused by the real-Git test. If a fixture fails, keep main unchanged, repair the candidate or its prerequisite, rerun the affected tests on the same PR and refresh review. A failed gate does not justify removing its assertion. Disposable local clones may be recreated in a new directory without changing the published history.

The [acceptance checklist](sprint_E.28_requirements_evidence.md), [handover](sprint_E.28_handover.md), [gallery](screenshots/index.html) and [chat archive](chat/index.html) preserve the state needed to resume. Exact release/deployment behavior belongs to E.29 and E.30.
