# E.27 / E.27.1 · Selective SQL transfers {#foundation-partner-transfers}

The [E.27 closure](../E.27/sprint_E.27_closure.md) records acceptance of the original CLI exercise. The [E.27.1 handover](../E.27.1/sprint_E.27.1_handover.md) and [capture gallery](../E.27.1/screenshots/index.html) preserve the earlier graphical rehearsal.

Use the mode selector to read the same step in CLI or VS Code. Each direction is a standalone exercise. Clone the receiver at the start of its section, fetch the sender from GitHub as `partner`, then clean up the receiving clone before starting the other direction.

## Start with the problem

A user enters `World` with a space on each side. The old formatter adds `Hello` and a separator space, then appends the name exactly as entered. Each `␠` below represents one space.

- Input name: `␠World␠`
- Old greeting: `Hello␠␠World␠`
- Fixed greeting: `Hello␠World`

The 1.x fix calls `trim(p_name)` before appending the name. A clean input of `World` gives the same greeting in both versions. Your task is to transfer just this fix to 2.x.

Next we work in the other direction. The 2.x team adds a length limit, makes the formatter use that limit, and installs the pieces in the right order. Those three changes belong together. Its separate diagnostics change serves another purpose and stays on 2.x.

You will practice in local training copies. The commands below do not push your work to GitHub. E.27 demonstrates direct transfers on main. [E.28](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) adds receiving pull requests. [E.29](../../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) adds the running APEX page and migration. [E.30](../../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases) adds feature, develop and release branches. The [approved design](../E.27/sprint_E.27_design.md) owns E.27's SQL-only scope.

## The few Git terms you need

A **repository** stores the history of a project. The **working tree** is the set of checked-out files you can open and edit. Each exercise opens one receiving working tree.

A **remote** is a named address for a repository. In this lesson, `origin` points to the receiving repository on GitHub and `partner` points to the sending repository on GitHub.

- **Clone** creates a local repository from an existing one. It downloads history, names the source remote `origin` by default, and checks out a starting version into a new folder. Use it to create the receiver for the direction you are practicing.
- **Fetch** brings history into a repository you already have. After you add the sending GitHub repository as a remote named `partner`, fetching it updates the **remote-tracking branch** `partner/main`, your local record of the partner's `main`. You can inspect the downloaded revisions while your checked-out files and local `main` stay where they were.

Git stores the fetched history, including versioned file contents, in its internal repository storage. A **submodule** records a separate repository at a specific commit and can have its own checked-out files in a subdirectory.

A **commit** records a snapshot of your files, with a message describing the change. The original whitespace fix is one commit. Cherry-picking creates a receiving commit with the same change.

Each commit has a **hash**, an identifier calculated by Git, often displayed in shortened form. Git calculates this value. Your receiving commit hashes can differ from the recorded results.

A **tag** gives a commit a readable name. For example, `v2.0.0` selects the exact 2.x release from which the forward exercise starts.

A **branch**, such as **main**, tracks the current commit in a line of work and advances as you add commits. A tag stays at its selected commit.

A **release** is a version published for others to use. In these repositories, each GitHub release is associated with a version tag, such as `v2.0.0`, and provides release notes and a downloadable SQL archive. The tag selects the source commit; the release makes that version available to users.

A **diff** shows which lines differ. **cherry-pick** applies only the commit IDs you choose to your local main. Its **-x** option records each source ID in the new receiving commit. Receiving commit IDs can differ even when the SQL change is the same. Use `type: description` for new subjects. The published source commits already use this format, so the receiving picks keep their subjects and add source attribution.

![In the forward exercise, fetch updates the receiver’s local partner/main from the partner’s main on GitHub. Cherry-picking the whitespace fix creates S2 on the receiver’s local main, which started at S1.](../E.27/selective-transfer-workflow.png)

::: {.vscode}

In the graphical workflow, Git Graph's **Record Origin** checkbox provides the `cherry-pick -x` attribution used by E.27. The observed environment used VS Code 1.147.0 and Git Graph 1.30.0 by mhutchie. These version numbers describe the retained replay.

:::

## 1. Prepare a training area

::: {.cli}

Use Bash on macOS, Linux or Git Bash on Windows, with Git and GitHub CLI installed. Both GitHub CLI and Git over HTTPS need authenticated read access to the two private repositories. If GitHub CLI is your HTTPS credential helper, `gh auth setup-git` configures Git to use your current GitHub CLI authentication. Start a terminal anywhere and keep it open for both exercises so `E27_TRAINING` continues to name your training folder.

The first commands only check your installed Git and active GitHub account, then create an empty temporary folder. If either check fails, stop and ask the repository owner for setup/access help. This guide does not copy credentials. The last line prints where each disposable receiver will be created.

```bash
git --version
gh api user --jq .login
E27_TRAINING=$(mktemp -d "${TMPDIR:-/tmp}/e27-training.XXXXXX")
printf 'Training folder: %s\n' "$E27_TRAINING"
```

:::

::: {.vscode}

<span id="fr14-setup-profile"></span>

**Create a training profile.** Open the Command Palette with **Cmd+Shift+P** on macOS or **Ctrl+Shift+P** on Windows and Linux. Choose **Profiles: New Profile...**. Enter `Foundation Transfer Training` as the name, set **Copy from** to **None**, and click **Create**.

![The Profiles: New Profile command.](../E.28/screenshots/bug59-setup-create-profile-command.png)

![The empty training profile and the Create button.](../E.28/screenshots/bug59-setup-profile-form.png)

:::

::: {.vscode}

<span id="fr14-setup-window"></span>

**Open the training window.** Choose **Profiles: New Window with Profile...** and select **Foundation Transfer Training**. Keep the window confined to the synthetic exercise repositories.

![The command to open a new window with a specific profile.](../E.28/screenshots/bug59-setup-window-command.png)

![Foundation Transfer Training in the profile picker.](../E.28/screenshots/bug59-setup-select-profile.png)

:::

::: {.vscode}

<span id="fr14-setup-theme"></span>

**Set the theme.** Choose **Preferences: Color Theme**, then **Dark Modern**.

![The command for the installed color theme picker.](../E.28/screenshots/bug59-setup-theme-command.png)

![Dark Modern in the theme picker.](../E.28/screenshots/bug59-setup-dark-theme.png)

:::

::: {.vscode}

<span id="fr14-setup-search"></span>

**Find Git Graph.** Choose **View: Show Extensions** in the Command Palette. Enter `@id:mhutchie.git-graph` in the Marketplace search. Check that the result is **Git Graph** by **mhutchie**.

![Show Extensions in the Command Palette.](../E.28/screenshots/bug59-setup-extensions-command.png)

![The Marketplace result with the correct Git Graph publisher and the Install button.](../E.28/screenshots/bug59-setup-marketplace-install.png)

:::

::: {.vscode}

<span id="fr14-setup-install"></span>

**Install Git Graph.** Click **Install**. If prompted, check the publisher and choose **Trust Publisher & Install** if you trust **mhutchie**. Check that the extension details offer **Disable** and **Uninstall**. Git Graph supplies the **Record Origin** checkbox for the cherry-picks.

![The Marketplace confirmation identifies the Git Graph publisher.](../E.28/screenshots/bug59-setup-trust-publisher.png)

![Git Graph is installed in the training profile.](../E.28/screenshots/bug59-setup-extension-installed.png)

:::

::: {.vscode}

Use Git with authenticated HTTPS read access to both private E.27 Foundation repositories. Use a file manager to create one empty training directory. No Oracle service or APEX_CICD checkout is needed for the Git exercises. [Shared illustrated setup](../E.28/sprint_E.28_user_manual.html?mode=vscode#prepare-vs-code-for-the-exercises) · [Published setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/?mode=vscode#prepare-vs-code-for-the-exercises).

:::

**Checkpoint:** You have authenticated read access to both repositories and an empty local training directory.

::: {.vscode}

### Author the source changes in VS Code

Use the isolated training profile and separate disposable author clones. The receiving chapters use the published commits so every learner can compare against the original transfer. This exercise shows how the senders created those patches. Local commit IDs will differ.

Clone Foundation 1.x using the same **Git: Clone** and folder selection illustrated in the receiving chapters. In Git Graph, check out `v1.1.0` and create and check out an author branch, such as `author-whitespace`. In an external Bash terminal, use the same local-only synthetic Git identity shown in the receiving setup.

Open `sql/format_message.sql` from Explorer. Replace `return 'Hello '||p_name;` with `return 'Hello '||trim(p_name);` and save. In **Source Control → Changes**, select the file to verify that single-line diff.

![Source Control shows the actual whitespace fix in the formatter diff.](../E.27.1/screenshots/04-whitespace-fix-diff.png)

Select **Stage Changes (+)** for that file only, enter `fix: trim greeting name whitespace`, and select **Commit**. Open Git Graph, right-click the new commit and choose **Add Tag…**. Name the local tag `e27-whitespace-fix` and leave any push option unchecked. The published tag for the recorded source is `training/e27/trim`.

![Source Control shows a clean tree and the committed whitespace fix at the top of the graph.](../E.27.1/screenshots/05-source-fix-committed.png)

For the reverse author exercise, continue in a separate Foundation 2.x clone after applying the forward whitespace fix. Use the same Source Control diff, stage, commit and Git Graph tagging steps after each edit. The [complete reverse SQL](#complete-sql-added-by-the-reverse-transfer) gives the bodies and installer order.

1. In Explorer, create `sql/greeting_limit.sql` with the function that returns `80`. Save, stage only that file, commit with `feat: add shared greeting length limit prerequisite`, and tag `e27-define-limit`.

    ![The new greeting limit function is open in the VS Code editor.](../E.27.1/screenshots/15-reverse-prerequisite-sql-edit.png)

    ![The prerequisite is committed with no changes left to stage.](../E.27.1/screenshots/16-prerequisite-committed.png)

2. Create and save `sql/diagnostics.sql` as a separate change. Stage only that file, commit with `feat: add 2.x diagnostics`, and tag `e27-diagnostics-only`. This is the change to leave behind.

    ![The separate diagnostics function is visible in the editor and Explorer.](../E.27.1/screenshots/20-unrelated-diagnostics-saved.png)

3. Edit `sql/format_message.sql` to call the limit and reject an over-limit trimmed name. Inspect the diff, stage only the formatter, commit with `feat: enforce shared greeting length limit`, and tag `e27-use-limit`.

    ![The formatter diff shows the dependency on the new greeting limit.](../E.27.1/screenshots/21-dependent-formatter-diff.png)

4. Edit `sql/install.sql` so it installs `greeting_limit.sql` before `format_message.sql`. Inspect the diff, stage only the installer, commit with `fix: install greeting limit before dependent formatter`, and tag `e27-install-limit`.

    ![The installer diff adds the prerequisite above the dependent formatter.](../E.27.1/screenshots/22-installer-ordering-diff.png)

Open Git Graph and confirm each local tag labels its own commit. The transfer selects the limit, formatter and installer in that order. The diagnostics tag is intentionally between the selected commits. Close the author windows after you finish, using the cleanup steps below. Keep the exercise commits local.

![The original graphical rehearsal shows four separate reverse source commits with readable tags.](../E.27.1/screenshots/23-reverse-four-source-tags.png)

:::

## 2. Receive the single fix in 2.x

For **1.x → 2.x**, the receiver is 2.x at `v2.0.0`. The 1.x sender publishes the whitespace fix as `training/e27/trim`.

### Clone the 2.x receiver

::: {.cli}

Use the terminal where you set `E27_TRAINING`. Clone 2.x at the release tag, create local `main` there and set a training identity for the receiving commit.

```bash
git clone --branch v2.0.0 https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git "$E27_TRAINING/foundation-2x"
cd "$E27_TRAINING/foundation-2x"
git switch -c main
git config user.name 'Foundation training'
git config user.email 'foundation-training@example.invalid'
git status --short --branch
```

:::

::: {.vscode}

<span id="fr14-forward-clone"></span>

**Clone the 2.x receiver.** In the training window choose **Git: Clone**. Enter `https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2.x.git` and choose **Clone from URL**. Select the empty training directory as the parent.

![Git: Clone in the Command Palette.](../E.27.1/screenshots/fr14/clone-command.png)

![The private training receiver URL for 2.x.](../E.27.1/screenshots/fr14/forward-url.png)

![The folder picker for the 2.x receiver clone.](../E.27.1/screenshots/fr14/forward-destination.png)

:::

::: {.vscode}

<span id="fr14-forward-open"></span>

**Open the receiver.** If the clone is already open, check the Explorer root. Otherwise choose **File: Open Folder...** and select the new `APEX_CICD_E.27_Foundation_2.x` folder.

![File: Open Folder in the Command Palette.](../E.27.1/screenshots/fr14/open-command.png)

![The folder picker points to the disposable 2.x clone.](../E.27.1/screenshots/fr14/forward-open-folder.png)

![Explorer shows the opened 2.x repository.](../E.27.1/screenshots/fr14/forward-open-result.png)

:::

::: {.vscode}

<span id="fr14-forward-baseline"></span>

**Check out the receiving baseline.** Choose **Git Graph: View Git Graph**. Right-click the commit cell for the commit on the row labeled `v2.0.0`. Choose **Checkout...** and confirm **Yes, checkout** to detach HEAD in the disposable clone.

![Open Git Graph from the Command Palette.](../E.27.1/screenshots/fr14/graph-command.png)

![The receiving baseline row and its Checkout command.](../E.27.1/screenshots/fr14/forward-baseline-menu.png)

![The detached checkout confirmation names the exact baseline.](../E.27.1/screenshots/fr14/forward-checkout-confirm.png)

:::

::: {.vscode}

<span id="fr14-forward-delete-draft-main"></span>

**Remove the disposable local branch.** Right-click the local **main** label and choose **Delete Branch...**. Leave **Force Delete** and **Delete this branch on the remote** unchecked and confirm **Yes, delete**.

![The local main branch context menu offers Delete Branch.](../E.27.1/screenshots/fr14/forward-delete-menu.png)

![The confirmation leaves the remote deletion option unchecked.](../E.27.1/screenshots/fr14/forward-delete-confirm.png)

:::

::: {.vscode}

<span id="fr14-forward-new-main"></span>

**Recreate local main at the receiving baseline.** Right-click the `v2.0.0` row and choose **Create Branch...**. Enter `main`, check **Check out**, and click **Create Branch**. Check that the current branch marker points to the intended baseline.

![The receiving baseline context menu offers Create Branch.](../E.27.1/screenshots/fr14/forward-create-menu.png)

![The branch name is main and Check out is enabled.](../E.27.1/screenshots/fr14/forward-create-branch.png)

![The local main points to the intended receiving baseline.](../E.27.1/screenshots/fr14/forward-baseline-ready.png)

:::

::: {.vscode}

<span id="fr14-forward-identity"></span>

**Set the local training identity.** Select the gear for **Repository Settings** in Git Graph. Under **User Details**, choose **Edit**, use `Foundation training` and `foundation-training@example.invalid`, then click **Set User Details**.

![The synthetic repository settings show the User Details section.](../E.27.1/screenshots/fr14/forward-settings.png)

![Git Graph shows the local training name and email.](../E.27.1/screenshots/fr14/forward-identity.png)

:::

**Checkpoint:** Local `main` is clean and starts at `v2.0.0`.

### Fetch 1.x and inspect the fix

::: {.cli}

```bash
git remote add partner https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git
git fetch partner main
git fetch partner tag training/e27/trim
git show training/e27/trim -- sql/format_message.sql
git diff HEAD training/e27/trim -- sql/format_message.sql
```

:::

::: {.vscode}

<span id="fr14-forward-remote"></span>

**Fetch the sender.** In Git Graph **Repository Settings**, choose **Add Remote**. Enter `partner` and `https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git` as the fetch URL. Leave **Push URL** blank and **Fetch Immediately** selected. Click **Add Remote**, close Repository Settings and check that **partner/main** is in the graph.

![Repository Settings contains the Add Remote control.](../E.27.1/screenshots/fr14/forward-settings.png)

![The Add Remote dialog with Fetch Immediately on.](../E.27.1/screenshots/fr14/forward-remote.png)

![Git Graph displays the fetched partner/main ref.](../E.27.1/screenshots/fr14/forward-fetched.png)

:::

::: {.vscode}

<span id="fr14-forward-source"></span>

**Inspect the source fix.** Click `training/e27/trim` and select `sql/format_message.sql` in the changed files. Inspect the whitespace fix in the diff. Select the **Git Graph** tab to return.

![Git Graph shows the file changed by the source commit.](../E.27.1/screenshots/fr14/forward-source-files.png)

![The source diff shows the added trim call and the Git Graph tab.](../E.27.1/screenshots/fr14/forward-source-diff.png)

:::

**Checkpoint:** The source patch changes the return expression from `return 'Hello '||p_name;` to `return 'Hello '||trim(p_name);`. The receiver is still at `v2.0.0`.

### Apply and verify the fix

::: {.cli}

```bash
git cherry-pick -x training/e27/trim
git rev-list --count v2.0.0..HEAD
git diff v2.0.0 HEAD -- sql
git log -1 --format=%B
```

:::

::: {.vscode}

<span id="fr14-forward-pick-1"></span>

**Apply the whitespace fix.** Right-click `training/e27/trim` and choose **Cherry Pick...**. Enable **Record Origin**, leave **No Commit** unchecked, and click **Yes, cherry pick**.

![The context menu for source training/e27/trim offers Cherry Pick.](../E.27.1/screenshots/fr14/forward-pick-menu-1.png)

![Cherry-pick confirmation for training/e27/trim with Record Origin on.](../E.27.1/screenshots/fr14/forward-pick-confirm-1.png)

:::

::: {.vscode}

<span id="fr14-forward-result"></span>

**Verify the receiving fix.** Check that local **main** has one new commit. Select it, scroll the details to its source trailer, and select `sql/format_message.sql` to inspect the receiving diff.

![One receiving commit follows the 2.x baseline.](../E.27.1/screenshots/fr14/forward-pick-result.png)

![The receiving commit shows the source trailer.](../E.27.1/screenshots/fr14/forward-trailer-1.png)

![The receiving diff shows the expected trim call.](../E.27.1/screenshots/fr14/forward-receiving-diff.png)

:::

**Checkpoint:** Local `main` is one commit ahead of `v2.0.0`. Only `sql/format_message.sql` changed. The source trailer identifies the commit at `training/e27/trim`. The [recorded failing assertion](../E.27/tests/forward-before-red.log) and [passing assertion](../E.27/tests/forward-after-green.log) show `ORA-20210: whitespace regression` before the fix and `TRIM_PASS` afterward.

### Clean up the forward workflow

::: {.vscode}

<span id="fr14-forward-close"></span>

**Close the disposable workspace.** In the Command Palette choose **Workspaces: Close Workspace**.

![Workspaces: Close Workspace in the Command Palette.](../E.27.1/screenshots/fr14/forward-close.png)

:::

Preserve any results you need and close any outside terminal using the clone. In CLI mode, run `cd "$E27_TRAINING"`. Use your file manager to delete only the 2.x disposable clone. Its folder is `foundation-2x` in CLI mode and `APEX_CICD_E.27_Foundation_2x` in VS Code mode. Keep the parent training directory for the reverse exercise.

## 3. Receive the related changes in 1.x

For **2.x → 1.x**, start with a fresh 1.x receiver at `training/e27/trim`. That published commit already contains the 1.x whitespace fix and is the recorded parent of the three receiving changes.

### Clone the 1.x receiver

::: {.cli}

Use the terminal where you set `E27_TRAINING`. Clone 1.x, then set the local main of this fresh training copy to the recorded baseline. Set the training identity before creating the receiving commits.

```bash
git clone https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git "$E27_TRAINING/foundation-1x"
cd "$E27_TRAINING/foundation-1x"
git fetch origin tag training/e27/trim
git switch --detach training/e27/trim
git switch -C main
git config user.name 'Foundation training'
git config user.email 'foundation-training@example.invalid'
git status --short --branch
```

:::

::: {.vscode}

<span id="fr14-reverse-clone"></span>

**Clone the 1.x receiver.** In the training window choose **Git: Clone**. Enter `https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1.x.git` and choose **Clone from URL**. Select the empty training directory as the parent.

![Git: Clone in the Command Palette.](../E.27.1/screenshots/fr14/clone-command.png)

![The private training receiver URL for 1.x.](../E.27.1/screenshots/fr14/reverse-url.png)

![The folder picker for the 1.x receiver clone.](../E.27.1/screenshots/fr14/reverse-destination.png)

:::

::: {.vscode}

<span id="fr14-reverse-open"></span>

**Open the receiver.** If the clone is already open, check the Explorer root. Otherwise choose **File: Open Folder...** and select the new `APEX_CICD_E.27_Foundation_1.x` folder.

![File: Open Folder in the Command Palette.](../E.27.1/screenshots/fr14/open-command.png)

![The folder picker points to the disposable 1.x clone.](../E.27.1/screenshots/fr14/reverse-open-folder.png)

![Explorer shows the opened 1.x repository.](../E.27.1/screenshots/fr14/reverse-open-result.png)

:::

::: {.vscode}

<span id="fr14-reverse-baseline"></span>

**Check out the receiving baseline.** Choose **Git Graph: View Git Graph**. Right-click the commit cell for commit `training/e27/trim`. Choose **Checkout...** and confirm **Yes, checkout** to detach HEAD in the disposable clone.

![Open Git Graph from the Command Palette.](../E.27.1/screenshots/fr14/graph-command.png)

![The receiving baseline row and its Checkout command.](../E.27.1/screenshots/fr14/reverse-baseline-menu.png)

![The detached checkout confirmation names the exact baseline.](../E.27.1/screenshots/fr14/reverse-checkout-confirm.png)

:::

::: {.vscode}

<span id="fr14-reverse-delete-draft-main"></span>

**Remove the disposable local branch.** Right-click the local **main** label and choose **Delete Branch...**. Leave **Force Delete** and **Delete this branch on the remote** unchecked and confirm **Yes, delete**.

![The local main branch context menu offers Delete Branch.](../E.27.1/screenshots/fr14/reverse-delete-menu.png)

![The confirmation leaves the remote deletion option unchecked.](../E.27.1/screenshots/fr14/reverse-delete-confirm.png)

:::

::: {.vscode}

<span id="fr14-reverse-new-main"></span>

**Recreate local main at the receiving baseline.** Right-click the `training/e27/trim` row and choose **Create Branch...**. Enter `main`, check **Check out**, and click **Create Branch**. Check that the current branch marker points to the intended baseline.

![The receiving baseline context menu offers Create Branch.](../E.27.1/screenshots/fr14/reverse-create-menu.png)

![The branch name is main and Check out is enabled.](../E.27.1/screenshots/fr14/reverse-create-branch.png)

![The local main points to the intended receiving baseline.](../E.27.1/screenshots/fr14/reverse-baseline-ready.png)

:::

::: {.vscode}

<span id="fr14-reverse-identity"></span>

**Set the local training identity.** Select the gear for **Repository Settings** in Git Graph. Under **User Details**, choose **Edit**, use `Foundation training` and `foundation-training@example.invalid`, then click **Set User Details**.

![The synthetic repository settings show the User Details section.](../E.27.1/screenshots/fr14/reverse-settings.png)

![Git Graph shows the local training name and email.](../E.27.1/screenshots/fr14/reverse-identity.png)

:::

**Checkpoint:** Local `main` is clean at `training/e27/trim`.

### Fetch 2.x and select the dependent commits

Pick these source commits in order:

1. `training/e27/limit` adds `sql/greeting_limit.sql`, which returns 80.
2. `training/e27/formatter` makes `sql/format_message.sql` call the limit.
3. `training/e27/install` updates `sql/install.sql` to compile the limit before the formatter.

Skip the change tagged `training/e27/diagnostics`, which adds the separate 2.x diagnostics file. The [complete reverse SQL](#complete-sql-added-by-the-reverse-transfer) shows how the selected files fit together.

::: {.cli}

Fetch 2.x main and inspect the changed files in all four source commits.

```bash
git remote add partner https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git
git fetch partner main
git fetch partner tag training/e27/limit tag training/e27/diagnostics tag training/e27/formatter tag training/e27/install
git show --format=oneline --name-only \
  training/e27/limit \
  training/e27/diagnostics \
  training/e27/formatter \
  training/e27/install
git diff HEAD partner/main -- sql
```

:::

::: {.vscode}

<span id="fr14-reverse-remote"></span>

**Fetch the sender.** In Git Graph **Repository Settings**, choose **Add Remote**. Enter `partner` and `https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git` as the fetch URL. Leave **Push URL** blank and **Fetch Immediately** selected. Click **Add Remote**, close Repository Settings and check that **partner/main** is in the graph.

![Repository Settings contains the Add Remote control.](../E.27.1/screenshots/fr14/reverse-settings.png)

![The Add Remote dialog with Fetch Immediately on.](../E.27.1/screenshots/fr14/reverse-remote.png)

![Git Graph displays the fetched partner/main ref.](../E.27.1/screenshots/fr14/reverse-fetched.png)

:::

::: {.vscode}

<span id="fr14-reverse-sources"></span>

**Inspect the partner changes.** Click each source row in order, including the diagnostic. Use the changed files to identify the shared limit, diagnostics, formatter and installer.

![The shared limit file.](../E.27.1/screenshots/fr14/reverse-source-1.png)

![The diagnostic file to exclude.](../E.27.1/screenshots/fr14/reverse-source-2.png)

![The changed formatter.](../E.27.1/screenshots/fr14/reverse-source-3.png)

![The installer-order change.](../E.27.1/screenshots/fr14/reverse-source-4.png)

:::

### Apply and verify the three changes

::: {.cli}

Cherry-pick the three training tags in order and inspect the resulting commits, changed files and source trailers. The source-to-receiver diff for the three transferred files should be empty.

```bash
git cherry-pick -x training/e27/limit training/e27/formatter training/e27/install
git rev-list --count training/e27/trim..HEAD
git diff --name-only training/e27/trim HEAD -- sql
git log --reverse --format=%B training/e27/trim..HEAD
git diff --exit-code training/e27/install HEAD -- sql/greeting_limit.sql sql/format_message.sql sql/install.sql
test ! -e sql/diagnostics.sql && printf 'PASS: diagnostics.sql was left behind\n'
```

:::

::: {.vscode}

<span id="fr14-reverse-pick-1"></span>

**Apply the shared limit first.** Right-click `training/e27/limit` and choose **Cherry Pick...**. Enable **Record Origin**, leave **No Commit** unchecked, and click **Yes, cherry pick**.

![The context menu for source training/e27/limit offers Cherry Pick.](../E.27.1/screenshots/fr14/reverse-pick-menu-1.png)

![Cherry-pick confirmation for training/e27/limit with Record Origin on.](../E.27.1/screenshots/fr14/reverse-pick-confirm-1.png)

:::

::: {.vscode}

<span id="fr14-reverse-pick-2"></span>

**Apply the formatter second.** Right-click `training/e27/formatter` and choose **Cherry Pick...**. Enable **Record Origin**, leave **No Commit** unchecked, and click **Yes, cherry pick**.

![The context menu for source training/e27/formatter offers Cherry Pick.](../E.27.1/screenshots/fr14/reverse-pick-menu-2.png)

![Cherry-pick confirmation for training/e27/formatter with Record Origin on.](../E.27.1/screenshots/fr14/reverse-pick-confirm-2.png)

:::

::: {.vscode}

<span id="fr14-reverse-pick-3"></span>

**Apply the installer change third.** Right-click `training/e27/install` and choose **Cherry Pick...**. Enable **Record Origin**, leave **No Commit** unchecked, and click **Yes, cherry pick**.

![The context menu for source training/e27/install offers Cherry Pick.](../E.27.1/screenshots/fr14/reverse-pick-menu-3.png)

![Cherry-pick confirmation for training/e27/install with Record Origin on.](../E.27.1/screenshots/fr14/reverse-pick-confirm-3.png)

:::

::: {.vscode}

<span id="fr14-reverse-result"></span>

**Verify source attribution.** Select each of the three receiving commits on local **main** and scroll the details to its source trailer.

![Three receiving commits follow the recorded 1.x baseline.](../E.27.1/screenshots/fr14/reverse-pick-result.png)

![The prerequisite source trailer.](../E.27.1/screenshots/fr14/reverse-trailer-1.png)

![The formatter source trailer.](../E.27.1/screenshots/fr14/reverse-trailer-2.png)

![The installer source trailer.](../E.27.1/screenshots/fr14/reverse-trailer-3.png)

:::

::: {.vscode}

<span id="fr14-reverse-files"></span>

**Verify the file tree.** In Explorer expand **sql** and open `install.sql`. Check that it loads `greeting_limit.sql` before `format_message.sql` and that `diagnostics.sql` is absent from the expanded folder.

![Explorer and the actual installer show the selected files, dependency order and exclusion of diagnostics.](../E.27.1/screenshots/fr14/reverse-installer.png)

:::

**Checkpoint:** Local `main` is three commits ahead of `training/e27/trim`. The changed files are `sql/greeting_limit.sql`, `sql/format_message.sql` and `sql/install.sql`. The 1.x API still declares `legacy_write`. Diagnostics stays on 2.x. The [transfer map](../E.27/tests/transfer-map.json) and [receiving diff](../E.27/tests/reverse-received.diff) preserve the original result.

### Clean up the reverse workflow

::: {.vscode}

<span id="fr14-reverse-close"></span>

**Close the disposable workspace.** In the Command Palette choose **Workspaces: Close Workspace**.

![Workspaces: Close Workspace in the Command Palette.](../E.27.1/screenshots/fr14/reverse-close.png)

:::

Preserve any results you need and close any outside terminal using the clone. In CLI mode, run `cd "$E27_TRAINING"`. Use your file manager to delete only the 1.x disposable clone. Its folder is `foundation-1x` in CLI mode and `APEX_CICD_E.27_Foundation_1x` in VS Code mode.

## 4. Recognize success and recover safely

### Completion and recovery

You have completed the Git lesson when you can identify the sender and receiver in each exercise, show why one commit went forward and three came back, and show that diagnostics stayed on 2.x. These local history checks do not execute Oracle. The published exercise additionally passed real receiving SQL checks and independent release validation.

::: {.cli}

If cherry-pick reports a conflict, stop rather than guessing which SQL to keep. In the affected local clone, `git cherry-pick --abort` returns to the pre-transfer state. A maintainer can deliberately resolve a conflict with `git cherry-pick --continue`, then rerun the receiving checks. Do not push these historical training copies over the newer published main. For future real work, start from current receiving main, fetch again if it advances, compare and select afresh, validate, then publish normally. E.28 adds the receiving PR review step.

:::

::: {.vscode}

<span id="fr14-abort"></span>

**Recover from a cherry-pick conflict.** Stop and choose **Git: Abort Cherry Pick** for the affected receiving repository. The terminal equivalent is `git cherry-pick --abort` from that clone. In the reverse exercise each graphical pick is separate, so aborting the current pick leaves earlier successful picks in place.

![A real training conflict shows the Abort Cherry Pick command.](../E.27.1/screenshots/manual/abort-cherry-pick.jpg)

:::

::: {.vscode}

<span id="fr14-recovery-graph"></span>

**Check the receiving history before retrying.** Open the **Git Graph** tab and confirm that the receiving branch points to the commit immediately before the failed pick. The example shows a receiver at the clean starting baseline. Keep Publish Branch, Sync and Push for work based on current receiving main.

![Example of the receiving graph at a known clean baseline.](../E.27.1/screenshots/fr14/reverse-baseline-ready.png)

:::

Continue with E.28 to review these same SQL selections in the receiving repositories before merging.

::: {.cli}

[Next lesson · E.28 receiving pull requests (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/?mode=cli)

:::

::: {.vscode}

[Next lesson · E.28 receiving pull requests (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/?mode=vscode)

:::

## Reference: receiving SQL and real validation

This section is for repeating the Oracle checks with the prepared lab operator. You can finish the local Git lesson above without a database. Full SQL qualification requires the existing APEX_CICD checkout containing this guide's verifier, authenticated GitHub CLI and the prepared apex-cicd/apex-db Podman service. GitHub Actions also validated the releases in its own disposable Oracle service. No APEX page or migration runs in E.27.

Open a terminal at the root of the existing APEX_CICD checkout. In VS Code, you can open the project folder and choose **Terminal → New Terminal**. The validation command below checks for `tests/foundation_partners.py` and `progress/E.27/new_tests.manifest` before it starts.

### Complete baseline SQL

Use Git, authenticated GitHub CLI access to both private repositories, and an isolated Oracle FREEPDB1 fixture environment. The local verified environment uses the prepared apex-cicd Podman connection and apex-db container. Its SYS boundary is laboratory-only, never a production/CI credential. GitHub Actions uses its own disposable Oracle service. No credential/settings file is stored in checkout scratch. The release workflow and tests/ci.sql show that isolated service's exact preparation.

The fixture derives its history/settings and savepoint-protected paired writes from the E.13/E.14 bridge experiment. 1.x accepts arbitrary text through legacy_write; 2.x accepts a greeting template and one name through template_write. Both preserve the original greeting and language setting. Source below is complete for the initial baseline, before invocation; same-named common files are identical on both lines.

### Common baseline: sql/tables.sql

```sql
create table history(id number primary key, message varchar2(100));
create table details(id number primary key references history(id), template varchar2(20), person varchar2(80));
create table settings(k varchar2(20) primary key,v varchar2(20));
insert into settings values('language','en');
insert into history values(0,'retained greeting');
insert into details values(0,'literal','retained greeting');
commit;
```

### Common baseline: sql/format_message.sql

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||p_name;
end;
/
```

### Common baseline: sql/save_message.sql

```sql
create or replace procedure save_message(i number,msg varchar2,t varchar2,p varchar2,fail_between boolean default false) is
begin
savepoint paired_call;
insert into history values(i,msg);
if fail_between then raise_application_error(-20101,'injected between writes'); end if;
insert into details values(i,t,p);
exception when others then rollback to paired_call; raise;
end;
/
```

### Common baseline: sql/install.sql

```sql
@@tables.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

### Common baseline: tests/common.sql

```sql
declare n number; begin
select count(*) into n from all_objects where owner=sys_context('USERENV','CURRENT_SCHEMA') and status<>'VALID';
if n<>0 then raise_application_error(-20201,'invalid objects'); end if;
if format_message('World')<>'Hello World' then raise_application_error(-20202,'render mismatch'); end if;
begin save_message(99,'test','literal','test',true); raise_application_error(-20203,'missing injected failure');
exception when others then if sqlcode<>-20101 then raise; end if; end;
commit;
select count(*) into n from history where id=99;
if n<>0 then raise_application_error(-20204,'partial row leaked'); end if;
select count(*) into n from details where id=99;
if n<>0 then raise_application_error(-20204,'partial detail leaked'); end if;
select count(*) into n from history where id=0 and message='retained greeting';
if n<>1 then raise_application_error(-20205,'baseline lost'); end if;
select count(*) into n from settings where k='language' and v='en';
if n<>1 then raise_application_error(-20206,'configuration lost'); end if;
dbms_output.put_line('COMMON_PASS'); end;
/
```

### 1.x baseline: sql/api.sql

```sql
create or replace package foundation as
procedure legacy_write(i number,msg varchar2);
end;
/
create or replace package body foundation as
procedure legacy_write(i number,msg varchar2) is begin save_message(i,msg,'literal',msg); end;
end;
/
```

### 1.x baseline: tests/contract.sql

Both line contracts expect history row 1 to contain `Hello World`. Follow the input to see what each proves. Here 1.x receives the complete literal `Hello World` in `legacy_write`. In the 2.x contract below, the caller supplies the template `greeting` and the single name `World`; `template_write` calls the formatter to produce the stored message. Neither clean-input example exercises the whitespace defect.

```sql
begin foundation.legacy_write(1,'Hello World'); commit; end;
/
declare s varchar2(100); n number; begin
select message into s from history where id=1;
if s<>'Hello World' then raise_application_error(-20207,'line contract failed'); end if;
select count(*) into n from details where id=1;
if n<>1 then raise_application_error(-20208,'detail missing'); end if;
dbms_output.put_line('LINE_1_PASS'); end;
/
```

### 2.x baseline: sql/api.sql

```sql
create or replace package foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list);
end;
/
create or replace package body foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list) is begin
if t is null or t<>'greeting' or names.count<>1 or names(1) is null then raise_application_error(-20103,'template and one name required'); end if;
save_message(i,format_message(names(1)),t,names(1));
end;
end;
/
```

### 2.x baseline: tests/contract.sql

```sql
begin foundation.template_write(1,'greeting',sys.odcivarchar2list('World')); commit; end;
/
declare s varchar2(100); n number; begin
select message into s from history where id=1;
if s<>'Hello World' then raise_application_error(-20207,'line contract failed'); end if;
select count(*) into n from details where id=1;
if n<>1 then raise_application_error(-20208,'detail missing'); end if;
dbms_output.put_line('LINE_2_PASS'); end;
/
begin
begin foundation.template_write(2,'invalid',sys.odcivarchar2list('World')); raise_application_error(-20209,'invalid template accepted');
exception when others then if sqlcode<>-20103 then raise; end if; end;
end;
/
```

### Complete SQL added by the reverse transfer

### Reverse source: sql/greeting_limit.sql

```sql
create or replace function greeting_limit return number is
begin
return 80;
end;
/
```

### Reverse source: sql/format_message.sql

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/
```

### Reverse source: sql/install.sql

```sql
@@tables.sql
@@greeting_limit.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

### Reverse source: sql/diagnostics.sql — excluded

```sql
create or replace function line_diagnostic return varchar2 is
begin
return '2x-only diagnostic';
end;
/
```

### Explain the fixture execution

The small verifier downloads the four published archives, checks their SHA-256 and source IDs, compares every archived file with tagged Git, and runs each actual SQLPlus installer/common/line assertion in a fresh E27-owned schema. SQLPlus processes its own @@ includes. The helper supplies only copied-file paths and a unique schema name. It does not replace GitHub Actions or implement a second SQL engine. Fixture schemas and diagnostic logs are retained for inspection. No private credentials or saved settings are copied.

The preparation below shows the complete SQL wrapper used for the disposable CI schema; the local verifier substitutes unique schema names and copied-file paths. Its actual installer and assertion sources are shown above. The fixed E27_CI name is only for a fresh disposable service.

```sql
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
create user E27_CI no authentication quota 20m on users;
alter session set current_schema=E27_CI;
@sql/install.sql
@tests/common.sql
@tests/contract.sql
prompt E27_COMPLETE
exit
```

The transferred formatter also receives these assertions. In the first SQL literal, there is one space on each side of World. The expected result has one separator and no trailing space. The second assertion constructs 81 characters with `rpad`. It passes only when the formatter raises `-20106`. An accepted long name triggers the test failure `-20211`. The first assertion runs on releases with the trim fix and the second on releases with the length limit.

```sql
begin
if format_message(' World ')<>'Hello World' then
raise_application_error(-20210,'whitespace regression');
end if;
end;
/
begin
begin
if format_message(rpad('x',81,'x')) is not null then
raise_application_error(-20211,'long name accepted');
end if;
exception when others then
if sqlcode<>-20106 then raise; end if;
end;
end;
/
```

Run the following only from the prepared APEX_CICD project terminal described above. The two file checks guard the test command. If either fails, the block prints “Open a terminal in the APEX_CICD folder” and does not start Oracle verification. The block returns a failure status and keeps your terminal open. The test command independently checks all four published releases and creates fresh isolated SQL fixtures. It does not publish Git changes.

```bash
if test -f tests/foundation_partners.py &&
   test -f progress/E.27/new_tests.manifest; then
  bash tests/run.sh --integration --new-only progress/E.27/new_tests.manifest
else
  printf '%s\n' 'Open a terminal in the APEX_CICD folder' >&2
  false
fi
```

**Checkpoint:** Each installed fixture prints COMMON_PASS, LINE_1_PASS or LINE_2_PASS, and E27_COMPLETE. The final runner summary is **Tests: 1; failed: 0**. That is one registered integration entry checking four releases. The original fixture rows show ID 0 = retained greeting, ID 1 = Hello World and language = en. The [actual live query](../E.27/tests/live-review.log) records those values. An invalid prerequisite, error or missing pass marker is a stop condition.

## Published source identities

[APEX_CICD_E.27_Foundation_1x v1.1.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.0) has its exact source and archive checksum in the [release receipts](../E.27/tests/releases.json).

[APEX_CICD_E.27_Foundation_1x v1.1.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.1) has its exact source and archive checksum in the [release receipts](../E.27/tests/releases.json).

[APEX_CICD_E.27_Foundation_2x v2.0.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.0) has its exact source and archive checksum in the [release receipts](../E.27/tests/releases.json).

[APEX_CICD_E.27_Foundation_2x v2.0.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.1) has its exact source and archive checksum in the [release receipts](../E.27/tests/releases.json).

The [release inventory](../E.27/tests/releases.json) is machine-readable. A3 downloads all four published archives, verifies checksums/source IDs, compares every archived file byte with its tagged Git source, then runs the actual SQLPlus installer/contracts against fresh Oracle schemas. Hosted jobs separately validate their exact revision before native GitHub release publication. The archived [1.x history](../E.27/tests/foundation-1x.bundle) and [2.x history](../E.27/tests/foundation-2x.bundle) preserve the Git exercise without storing credentials.

For baseline independence, peer snapshots before/after each baseline publication match exactly. The retained baseline schemas also remain unchanged. When 2.0.0 was published, 1.x had an unreleased maintenance commit ahead of its still-selected 1.1.0 release; that main SHA remained fixed throughout the publication. Independence here proves no peer update/release was required, not that every main branch is frozen forever at its initial commit.

## Native workflow and scope limits

Use the repository's manual Validate and release SQL simulation workflow to select a version. Its release job depends on the Oracle validation job and publishes the selected checked SHA, not whichever main happens to point to later. Existing baseline workflows and release URLs remain directly inspectable on GitHub. For a future maintenance release, record both repository state and intended source revision first, validate the revision, and use a new version/tag. No release overwrite or force push is part of this procedure.

The expected negative checks expose the original whitespace defect and missing prerequisite. The missing-prerequisite run correctly stopped with an O/S error; the initial matcher was corrected to recognize that output. An initial isolated regression launcher path failed preflight and was rerun with the absolute launcher path. Final ordered gates are separate from these development observations. No failed assertion was waived. The guide establishes bounded SQL-fixture transfer behavior; APEX migration, operational availability and production delivery remain outside E.27. E.28 introduces receiving PRs, E.29 runs the APEX demonstration, and E.30 introduces the full branch workflow.
