# E.28 · Review partner changes with pull requests {#review-foundation-transfers-through-receiving-prs}

This lesson continues the [E.27 and E.27.1 partner transfers](https://rstyczynski.github.io/APEX_CICD/repo_interchange/). You will review the same whitespace correction and ordered name-length changes through receiving PRs into `main`. [PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) and the [E.28 plan](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) own the requirements. The [design](sprint_E.28_design.md) owns the implementation choices.

**Verified receiving workflow:** forward PR #1 merged after a real failed Oracle check, native merge refusal and recovery on the same PR. The reverse PR selects the three dependent changes and excludes diagnostics. Exact current identities and final qualification are recorded in the [transfer receipt](tests/transfers.json). The historical private-repository restriction was resolved externally when both synthetic labs became public; native strict checks now include administrators.

Use the mode selector to switch between CLI and VS Code at shared checkpoints. Start at [CLI mode](sprint_E.28_user_manual.html?mode=cli) or [VS Code mode](sprint_E.28_user_manual.html?mode=vscode). The [presentation walkthrough](sprint_E.28_increment_demo.md), [gallery](screenshots/index.html), [acceptance checklist](sprint_E.28_requirements_evidence.md), [test record](sprint_E.28_tests.md) and [handover](sprint_E.28_handover.md) distinguish observed results from remaining work.

## How a receiving pull request works {#receiving-pr-introduction}

In E.27, you carried selected SQL changes into the other Foundation version. In this lesson, you give the receiving team a chance to check those changes before they land on its `main`. A **pull request (PR)** is a GitHub proposal to merge a **head branch** into a **base branch**. Here both are in the receiving repository. The short-lived receiving branch is the head, and the receiver’s `main` is the base.

Start the receiving branch from the receiver’s `main`. Fetch the partner’s `main` from GitHub to update your local view of that branch, `partner/main`, in the receiver clone’s `.git`. Fetch leaves the receiving branch at its starting point. For the forward transfer, **cherry-pick** the whitespace-fix commit from the fetched history. Git applies its change as a new commit on the receiving branch.

![Fetch updates the local partner/main from the partner’s main on GitHub. Cherry-pick creates U2 on the receiving branch from a selected source commit. A failed check blocks the PR until a correction is pushed and the checks are rerun.](receiving-pr-workflow.png)

Push the receiving branch and open the PR. **Files changed** shows the proposed SQL diff. The receiving maintainer reviews the diff and the contributor’s test evidence, and GitHub runs the required **receiving-fixture** check against the proposed merge. If the check fails, GitHub blocks the merge and `main` stays at its previous revision. Push the correction to the same head branch to update the same PR, rerun the checks, and refresh the review before merging. The diagram uses PR #123 as an example. The forward whitespace-fix exercise uses [PR #1](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1).

## 1. Prerequisites

Use Git, authenticated GitHub CLI and VS Code with the `code` command available. The VS Code setup below creates a separate training profile and installs Git Graph. The existing Oracle container is needed only for local qualification. GitHub Actions starts its own Oracle service. No APEX deployment or SQLcl PROJECT release occurs here.

Start in an APEX_CICD checkout. If you finished E.27 using only its two disposable receiver clones, open Bash in a new training directory and run `git clone https://github.com/rstyczynski/APEX_CICD.git` followed by `cd APEX_CICD`. Keep that project checkout for both directions.

Each cherry-pick creates a commit and needs a committer identity. The tagged source subjects already use `type: description`. Keep those subjects and the source trailers when receiving the changes. Set a synthetic identity inside each disposable E.28 receiver after cloning and before the first pick. Use an external Bash terminal in either mode and change to the receiver directory you opened. These local Git settings apply only to that clone.

```bash
git config --local user.name 'Foundation training'
git config --local user.email 'foundation-training@example.invalid'
git var GIT_COMMITTER_IDENT
```

Each transfer is a standalone exercise. Clone the receiver at the start of its workflow, fetch the sender’s `main` directly from GitHub as `partner`, and delete the disposable receiver clone when that workflow is complete.

:::: {.vscode}

### Prepare VS Code for the exercises

::: {#vscode-profile-command .vscode-operation}

**1. Open the Command Palette.** Press **Cmd+Shift+P** on macOS or **Ctrl+Shift+P** on Windows and Linux. Search for and select **Profiles: New Profile...**.

![The Command Palette offers Profiles: New Profile.](screenshots/bug59-setup-create-profile-command.png)

:::

::: {#vscode-profile-form .vscode-operation}

**2. Create an empty profile.** Enter `Foundation Transfer Training` as the name. Set **Copy from** to **None**, keep each content source at **None**, then click **Create**.

![The new profile form shows the training profile name, Copy from None and the Create button.](screenshots/bug59-setup-profile-form.png)

:::

::: {#vscode-profile-window .vscode-operation}

**3. Open an isolated window.** In the Command Palette choose **Profiles: New Window with Profile...**. Select **Foundation Transfer Training**. Keep the training window confined to the exercise repositories.

![The Profiles: New Window with Profile command opens the profile picker.](screenshots/bug59-setup-window-command.png)

![The picker shows Foundation Transfer Training as the selected profile.](screenshots/bug59-setup-select-profile.png)

:::

::: {#vscode-dark-theme .vscode-operation}

**4. Match the walkthrough theme.** In the Command Palette choose **Preferences: Color Theme**, then select **Dark Modern**.

![The Command Palette lists Preferences: Color Theme.](screenshots/bug59-setup-theme-command.png)

![The installed theme picker filters to Dark Modern.](screenshots/bug59-setup-dark-theme.png)

:::

::: {#vscode-extensions .vscode-operation}

**5. Open Extensions.** Choose **View: Show Extensions** in the Command Palette. In the Marketplace search box enter `@id:mhutchie.git-graph` and check that the result is **Git Graph** by **mhutchie**.

![The Command Palette offers View: Show Extensions.](screenshots/bug59-setup-extensions-command.png)

![The Marketplace shows the exact extension ID, publisher and Install button.](screenshots/bug59-setup-marketplace-install.png)

:::

::: {#vscode-install-extension .vscode-operation}

**6. Install Git Graph.** Click **Install**. If VS Code asks about the publisher, check that the prompt names **mhutchie** and select **Trust Publisher & Install** if you trust this publisher. When installation finishes, the Git Graph details show **Disable** and **Uninstall**.

![VS Code displays the Git Graph publisher confirmation.](screenshots/bug59-setup-trust-publisher.png)

![Git Graph is installed in the isolated profile.](screenshots/bug59-setup-extension-installed.png)

:::

Git Graph supplies **Record Origin**, the option that adds a source commit trailer. The captures use an isolated training profile, synthetic fixtures and the Dark Modern theme. [VS Code profile documentation](https://code.visualstudio.com/docs/configure/profiles) · [Extensions documentation](https://code.visualstudio.com/docs/configure/extensions/extensions)

::::

## 2. Receive the single whitespace fix

In the **1.x → 2.x** workflow, [2.x](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x) is the local receiver and [1.x](https://github.com/rstyczynski/APEX_CICD_E.28) stays on GitHub. Begin with a fresh 2.x exercise clone and use `training/e28/trim-base` as the receiving branch baseline.

::: {.cli}

### Clone the 2.x receiver

Run in the project checkout. These commands create the forward exercise clone and inspect the recorded receiver base.

```bash
E28_ROOT=$(git rev-parse --show-toplevel)
mkdir -p "$E28_ROOT/.local-apex/E.28/lesson/forward"
git clone https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x.git "$E28_ROOT/.local-apex/E.28/lesson/forward/APEX_CICD_E.28_Foundation_2x"
cd "$E28_ROOT/.local-apex/E.28/lesson/forward/APEX_CICD_E.28_Foundation_2x"
git fetch origin tag training/e28/trim-base
git show --stat training/e28/trim-base
```

:::

:::: {.vscode}

### Clone the 2.x receiver in VS Code

::: {#vscode-forward-clone-command .vscode-operation}

**Start the clone.** In the training window, open the Command Palette and choose **Git: Clone**.

![The Git: Clone command is selected.](screenshots/bug59-clone-command.png)

:::

::: {#vscode-forward-clone-url .vscode-operation}

**Choose the receiver URL.** Enter `https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x.git` and choose **Clone from URL**.

![The clone picker shows the APEX_CICD_E.28_Foundation_2x receiver URL.](screenshots/bug59-forward-clone-url.png)

:::

::: {#vscode-forward-clone-destination .vscode-operation}

**Choose a parent folder.** In your file manager, prepare an empty `.local-apex/E.28/lesson/forward` directory under the project checkout. In the clone dialog select it as **Repository Destination**. The screenshot uses a temporary exercise directory with the same role.

![The destination picker points to the disposable forward exercise directory.](screenshots/bug59-forward-clone-destination.png)

:::

::: {#vscode-forward-open-receiver .vscode-operation}

**Open the receiver.** If the clone is already open, check the Explorer root. Otherwise choose **File: Open Folder...** in the Command Palette and select the new `APEX_CICD_E.28_Foundation_2x` folder.

![The Command Palette offers File: Open Folder.](screenshots/bug59-open-folder-command.png)

![The folder picker identifies the APEX_CICD_E.28_Foundation_2x clone.](screenshots/bug59-forward-open-folder.png)

![Explorer shows the opened APEX_CICD_E.28_Foundation_2x clone.](screenshots/bug59-forward-open-result.png)

:::

::: {#vscode-forward-open-graph .vscode-operation}

**Find the baseline.** In the Command Palette choose **Git Graph: View Git Graph**. Locate the row labeled `training/e28/trim-base`.

![The Command Palette offers the Git Graph view.](screenshots/bug59-open-git-graph.png)

![Git Graph shows the receiver baseline training/e28/trim-base.](screenshots/bug59-forward-baseline.png)

:::



::::

**Checkpoint:** fetching and browsing a partner history do not apply it to the receiving main. Each transfer must start a receiving branch from the intended receiving main baseline.

The source fix is tagged `training/e28/trim` on the 1.x sender. Its entire SQL change replaces the return expression with `return 'Hello '||trim(p_name);`. The complete resulting formatter is:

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
git fetch partner tag training/e28/trim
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

:::: {.vscode}

### Select the source commit in Git Graph

::: {#vscode-forward-remote .vscode-operation}

**Add and fetch the partner.** In Git Graph, click the gear for **Repository Settings**, then **Add Remote**. Enter `partner` as the name and `https://github.com/rstyczynski/APEX_CICD_E.28.git` as the fetch URL. Leave **Fetch Immediately** checked and click **Add Remote**. Close Repository Settings after the fetch and find **partner/main** in the graph.

![Repository Settings contains the Add Remote control.](screenshots/bug59-forward-remote-settings.png)

![The Add Remote dialog shows the partner fetch URL and Fetch Immediately checked.](screenshots/bug59-forward-add-remote.png)

![The Git Graph shows the fetched partner/main ref.](screenshots/bug59-forward-fetch-result.png)

:::

::: {#vscode-forward-branch .vscode-operation}

**Create and check out the receiving branch.** Right-click `training/e28/trim-base`, choose **Create Branch...**, enter `receive/trim-name` and check **Check out**. Click **Create Branch**. In Git Graph, check that the receiving branch label and the checked-out marker appear at the baseline.

![The Create Branch dialog targets training/e28/trim-base and has Check out enabled.](screenshots/bug59-forward-create-branch.png)

![The checked-out receiving branch receive/trim-name points to its baseline.](screenshots/bug59-forward-checkout.png)

:::

::: {#vscode-forward-pick .vscode-operation}

**Cherry-pick the whitespace fix.** Right-click commit `training/e28/trim` and choose **Cherry Pick...**. Check **Record Origin**, leave **No Commit** unchecked, and click **Yes, cherry pick**. Find the single new commit on your receiving branch.

![The commit context menu offers Cherry Pick for the selected source.](screenshots/bug59-forward-cherry-pick-menu.png)

![The dialog identifies the whitespace fix, with Record Origin on and No Commit off.](screenshots/bug59-forward-cherry-pick-confirm.png)

![One new commit appears above the receiving baseline.](screenshots/bug59-forward-pick-result.png)

:::

::: {#vscode-forward-inspect .vscode-operation}

**Inspect the receiving change.** Click the new commit and scroll its details to the source trailer, then click `format_message.sql` in the changed files to view the diff.

![The receiving commit details show the training/e28/trim source trailer and the changed SQL file.](screenshots/bug59-forward-inspect-commit.png)

![The actual editor diff shows the added trim call.](screenshots/bug59-forward-inspect-diff.png)

:::

::: {#vscode-forward-publish .vscode-operation}

**Publish only for a new exercise PR on your own receiving remote.** From the Command Palette choose **Git: Publish Branch...** and select **origin** when prompted. To review the sprint PR, continue directly to the GitHub checkpoint.

![The Command Palette shows the Git: Publish Branch command.](screenshots/bug59-forward-publish-branch.png)

![The publish picker distinguishes the receiver origin from the sender partner.](screenshots/bug59-forward-publish-remote.png)

:::

The [forward rehearsal receipt](tests/vscode-forward-rehearsal.json) records the historical exercise. The fresh screenshot rehearsal uses a disposable branch at the same baseline. The [actual sprint PR](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1) shows the receiving change under **Files changed**.

::::

**Checkpoint:** [the forward receiving PR](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1) ended with one receiving commit after the deliberate failure and recovery. Only `sql/format_message.sql` changes. Its `-x` trailer names the source fix. Receiver main remains unchanged until the PR merge. [Actual diff capture](screenshots/02-forward-pr-exact-diff.png) and [PR record](tests/forward-pr-initial.json) support that observation.

![Actual forward PR diff. Exactly one formatter return expression changes. Evidence: initial forward PR record and capture 02.](screenshots/02-forward-pr-exact-diff.png)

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

:::: {.vscode}

### Inspect the receiving review in GitHub

In your browser, open **Checks** on the receiving PR and select **receiving-fixture** to inspect the candidate and Oracle execution. Return to the PR conversation and read the developer scenarios and maintainer review. Inspect whether GitHub permits the current candidate.

![The real receiving-fixture check succeeded on the original forward candidate.](screenshots/03-forward-native-check-passed.png)

::::

**Checkpoint:** the initial candidate passed, but the private account could not enforce checks. After both labs became public through an external change, strict native protection enabled. On this same PR, the deliberate failure used `rtrim`, leaving leading whitespace. Local and hosted run `47932151921` failed with ORA-20210. An actual native merge request returned HTTP 405, “Required status check receiving-fixture is failing.” Main remained unchanged. [Refusal record](tests/forward-blocked-merge.log) and [failed UI](screenshots/17-native-failed-check-merge-disabled.png) preserve both boundaries.

The contributor restored the exact original patch on [the forward receiving PR](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1). Local checks passed again. Native run `47932644630` passed on the recovered merge candidate. The maintainer refreshed review of those identities, source attribution and exact one-file scope before native merge. [The forward PR](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1) then merged into 2.x main. No bypass occurred. [Recovered developer results](tests/forward-recovered-developer.log), [hosted results](tests/forward-recovered-hosted.log) and [merged PR](tests/forward-pr-merged.json) preserve the result.

![A real failing required check disables merge on the same forward PR. Capture 17 and the HTTP 405 record establish failure behavior.](screenshots/17-native-failed-check-merge-disabled.png)

![The restored candidate passes and native GitHub offers merge. Capture 18 precedes the merge outcome in capture 19.](screenshots/18-forward-recovered-ready-to-merge.png)

When merging a new reviewed forward PR in GitHub, choose **Create a merge commit**. Enter `fix: receive the greeting whitespace correction` as the commit subject, then select **Confirm merge**.

### Clean up the forward workflow

:::: {.vscode}

::: {#vscode-forward-close-workspace .vscode-operation}

**Close the disposable workspace.** In the Command Palette choose **Workspaces: Close Workspace**.

![The Command Palette shows Workspaces: Close Workspace.](screenshots/bug59-forward-close-folder.png)

:::

::::

After preserving any work you need and returning any open terminals to the project checkout, delete only the disposable `.local-apex/E.28/lesson/forward/APEX_CICD_E.28_Foundation_2x` folder in your file manager. Start the reverse workflow in the same training profile with a fresh 1.x receiver.

## 4. Receive the ordered dependent changes back

In the **2.x → 1.x** workflow, [1.x](https://github.com/rstyczynski/APEX_CICD_E.28) is the local receiver and [2.x](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x) stays on GitHub. Begin with a fresh 1.x exercise clone and use `training/e28/limit-base` as the receiving branch baseline.

::: {.cli}

### Clone the 1.x receiver

Run in the project checkout. These commands create the reverse exercise clone and inspect the recorded receiver base.

```bash
E28_ROOT=$(git rev-parse --show-toplevel)
mkdir -p "$E28_ROOT/.local-apex/E.28/lesson/reverse"
git clone https://github.com/rstyczynski/APEX_CICD_E.28.git "$E28_ROOT/.local-apex/E.28/lesson/reverse/APEX_CICD_E.28"
cd "$E28_ROOT/.local-apex/E.28/lesson/reverse/APEX_CICD_E.28"
git fetch origin tag training/e28/limit-base
git show --stat training/e28/limit-base
```

:::

:::: {.vscode}

### Clone the 1.x receiver in VS Code

::: {#vscode-reverse-clone-command .vscode-operation}

**Start the clone.** In the training window, open the Command Palette and choose **Git: Clone**.

![The Git: Clone command is selected.](screenshots/bug59-clone-command.png)

:::

::: {#vscode-reverse-clone-url .vscode-operation}

**Choose the receiver URL.** Enter `https://github.com/rstyczynski/APEX_CICD_E.28.git` and choose **Clone from URL**.

![The clone picker shows the APEX_CICD_E.28 receiver URL.](screenshots/bug59-reverse-clone-url.png)

:::

::: {#vscode-reverse-clone-destination .vscode-operation}

**Choose a parent folder.** In your file manager, prepare an empty `.local-apex/E.28/lesson/reverse` directory under the project checkout. In the clone dialog select it as **Repository Destination**. The screenshot uses a temporary exercise directory with the same role.

![The destination picker points to the disposable reverse exercise directory.](screenshots/bug59-reverse-clone-destination.png)

:::

::: {#vscode-reverse-open-receiver .vscode-operation}

**Open the receiver.** If the clone is already open, check the Explorer root. Otherwise choose **File: Open Folder...** in the Command Palette and select the new `APEX_CICD_E.28` folder.

![The Command Palette offers File: Open Folder.](screenshots/bug59-open-folder-command.png)

![The folder picker identifies the APEX_CICD_E.28 clone.](screenshots/bug59-reverse-open-folder.png)

![Explorer shows the opened APEX_CICD_E.28 clone.](screenshots/bug59-reverse-open-result.png)

:::

::: {#vscode-reverse-open-graph .vscode-operation}

**Find the baseline.** In the Command Palette choose **Git Graph: View Git Graph**. Locate the row labeled `training/e28/limit-base`.

![The Command Palette offers the Git Graph view.](screenshots/bug59-open-git-graph.png)

![Git Graph shows the receiver baseline training/e28/limit-base.](screenshots/bug59-reverse-baseline.png)

:::



::::

The 2.x source development replays the original three name-length commits with diagnostics between the first and second. Its protected main receives this preparation through [source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2). The [source map](tests/reverse-source-map.json) preserves full original and replayed identities.

1. `training/e27/limit` is replayed as `training/e28/limit`: define the shared limit.
2. `training/e27/formatter` is replayed as `training/e28/formatter`: call the limit from the formatter.
3. `training/e27/install` is replayed as `training/e28/install`: install the prerequisite first.

Leave out the diagnostic replay from [source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2).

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

Run in the 1.x exercise clone you just created. Fetch the 2.x sender’s `main` from GitHub, create the receiving branch at its recorded baseline and cherry-pick the three mapped commits with source trailers.

```bash
git remote add partner https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x.git
git fetch partner main
git fetch partner tag training/e28/limit tag training/e28/formatter tag training/e28/install
git switch -c receive/name-limit training/e28/limit-base
git cherry-pick -x training/e28/limit training/e28/formatter training/e28/install
git log --reverse --format=full training/e28/limit-base..HEAD
git diff training/e28/limit-base HEAD -- sql
gh pr view 1 --repo rstyczynski/APEX_CICD_E.28
gh pr diff 1 --repo rstyczynski/APEX_CICD_E.28
gh pr checks 1 --repo rstyczynski/APEX_CICD_E.28
```

:::

:::: {.vscode}

### Select the dependent commits in Git Graph

::: {#vscode-reverse-remote .vscode-operation}

**Add and fetch the partner.** In Git Graph, click the gear for **Repository Settings**, then **Add Remote**. Enter `partner` as the name and `https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x.git` as the fetch URL. Leave **Fetch Immediately** checked and click **Add Remote**. Close Repository Settings after the fetch and find **partner/main** in the graph.

![Repository Settings contains the Add Remote control.](screenshots/bug59-reverse-remote-settings.png)

![The Add Remote dialog shows the partner fetch URL and Fetch Immediately checked.](screenshots/bug59-reverse-add-remote.png)

![The Git Graph shows the fetched partner/main ref.](screenshots/bug59-reverse-fetch-result.png)

:::

::: {#vscode-reverse-branch .vscode-operation}

**Create and check out the receiving branch.** Right-click `training/e28/limit-base`, choose **Create Branch...**, enter `receive/name-limit` and check **Check out**. Click **Create Branch**. In Git Graph, check that the receiving branch label and the checked-out marker appear at the baseline.

![The Create Branch dialog targets training/e28/limit-base and has Check out enabled.](screenshots/bug59-reverse-create-branch.png)

![The checked-out receiving branch receive/name-limit points to its baseline.](screenshots/bug59-reverse-checkout.png)

:::

::: {#vscode-reverse-pick-1 .vscode-operation}

**Pick the shared limit first.** Right-click `training/e28/limit`, choose **Cherry Pick...**, enable **Record Origin**, leave **No Commit** unchecked and click **Yes, cherry pick**.

![The source prerequisite commit is selected in the Git Graph context menu.](screenshots/bug59-reverse-cherry-pick-menu.png)

![Git Graph confirms the first receiving pick.](screenshots/bug59-reverse-cherry-pick-1.png)

:::

::: {#vscode-reverse-pick-2 .vscode-operation}

**Pick the formatter change second.** Apply `training/e28/formatter` with the same options. Skip the diagnostics commit.

![Git Graph confirms the second receiving pick.](screenshots/bug59-reverse-cherry-pick-2.png)

:::

::: {#vscode-reverse-pick-3 .vscode-operation}

**Pick the installer change third.** Apply `training/e28/install` with the same options. Check that the receiving branch shows exactly three new commits.

![Git Graph confirms the third receiving pick.](screenshots/bug59-reverse-cherry-pick-3.png)

![The receiving branch contains the three selected changes.](screenshots/bug59-reverse-pick-result.png)

:::

::: {#vscode-reverse-inspect .vscode-operation}

**Inspect the three source trailers in order.** Click each new receiving commit in Git Graph and scroll its details to the corresponding source SHA.

![The first receiving commit preserves the shared limit source trailer.](screenshots/bug59-reverse-inspect-1.png)

![The second receiving commit preserves the formatter source trailer.](screenshots/bug59-reverse-inspect-2.png)

![The third receiving commit preserves the installer source trailer.](screenshots/bug59-reverse-inspect-3.png)

:::

::: {#vscode-reverse-installer .vscode-operation}

**Check the installer.** In the third commit, select `install.sql` in the changed files. Confirm that it includes `greeting_limit.sql` before `format_message.sql`.

![The installer diff adds the greeting limit before the formatter.](screenshots/bug59-reverse-inspect-installer.png)

:::

In your browser, open the [actual reverse PR](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1). Inspect **Commits**, **Files changed**, **Checks** and the receiving review. The [reverse rehearsal receipt](tests/vscode-reverse-rehearsal.json) documents the historical graphical replay.

::::

**Checkpoint:** [the reverse receiving PR](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1) preserves the shared limit, formatter and installer order. Exactly three SQL files change. No diagnostics enter 1.x. The [developer log](tests/reverse-developer.log) passes common, 1.x and transfer contracts, including 80-character acceptance and 81-character refusal, in an isolated Oracle schema with cleanup. Check the [final transfer receipt](tests/transfers.json) and [test record](sprint_E.28_tests.md) for merged identities and independent qualification.

![Actual reverse PR shows three commits and three SQL files. Diagnostics are absent. Capture 20 supports the diff review.](screenshots/20-reverse-pr-three-files.png)

When merging a new reviewed reverse PR in GitHub, choose **Create a merge commit**. Enter `feat: receive the shared greeting length limit` as the commit subject, then select **Confirm merge**.

### Clean up the reverse workflow

:::: {.vscode}

::: {#vscode-reverse-close-workspace .vscode-operation}

**Close the disposable workspace.** In the Command Palette choose **Workspaces: Close Workspace**.

![The Command Palette shows Workspaces: Close Workspace.](screenshots/bug59-reverse-close-folder.png)

:::

::::

After preserving any work you need and returning any open terminals to the project checkout, delete only the disposable `.local-apex/E.28/lesson/reverse/APEX_CICD_E.28` folder in your file manager.

## 5. Handoff and recovery

For each completed PR, record receiver base, source order, receiving head, tested merge candidate, successful check/run, reviewed revision and resulting main merge SHA. E.29 must use these actual main revisions. The [transfer receipt](tests/transfers.json) is the authoritative execution handoff: it preserves both exact receiving merges, reviewed heads and tested candidates. The 2.x source-development merge is a subsequent main descendant and must be distinguished from the forward receiving merge. E.29 must select the revision appropriate to its scenario explicitly.

If a cherry-pick conflicts, inspect the conflicting file and use **Abort Cherry Pick** in Git Graph or `git cherry-pick --abort` to restore the branch's preceding state. A dependent-first selection is refused by the real-Git test. If a fixture fails, keep main unchanged, repair the candidate or its prerequisite, rerun the affected tests on the same PR and refresh review. A failed gate does not justify removing its assertion. Disposable local clones may be recreated in a new directory without changing the published history.

The [acceptance checklist](sprint_E.28_requirements_evidence.md), [handover](sprint_E.28_handover.md), [gallery](screenshots/index.html) and [chat archive](chat/index.html) preserve the state needed to resume.

Continue to E.29 to see a reviewed page change deployed and verify the resulting greeting in the running app.

::: {.cli}
[Next lesson · E.29 APEX page transfer and migration (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli)
:::

::: {.vscode}
[Next lesson · E.29 APEX page transfer and migration (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode)
:::
