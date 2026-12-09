# E.29 live demonstration and slide walkthrough

This standalone walkthrough accompanies the [21-slide editable handover](sprint_E.29_increment_demo.pptx), [switchable manual](sprint_E.29_user_manual.html), [complete-source manual](sprint_E.29_user_manual.md), [39-capture gallery](screenshots/index.html) and [handover](sprint_E.29_handover.md). It presents actual native/Oracle and authenticated browser execution. No Product Owner attendance or unreceived feedback is invented.

## Preflight and actual route

Keep retained qualified829003 and completed request IDs unchanged. Controlled829004 already contains the receiving page and the one new browser greeting; do not resubmit to refresh. The manual displays complete SQL before native invocations and stages immutable inputs. Its CLI/VS Code paths converge on the same checkpoints; native SQLcl remains an explicit CLI boundary. [Actual browser execution](tests/browser-acceptance.md) records the completed live route and precise targets.

## Slide map

1. Cover: actual native migration and exact browser readback are verified.
2. Agenda: receiving page, separate consumer windows and preservation.
3. Receiving-page section divider.
4. Native responsibilities: Git/GitHub selection/checks, SQLcl PROJECT delivery and real Oracle/APEX state.
5. Rehearse attributed selection from historical263e004 using complete commands and acquired repository inputs.
6. Actual native VS Code source-trailer amendment and independent exact-tree proof.
7. Actual failed receiving-native check, strict merge refusal and corrected current candidate/review.
8. Actual original829004 Home/Create greeting before receiving deployment; original history is1/Hello World.
9. Actual receiving Save partner greeting with Hello E29/World review inputs; one click succeeds.
10. Actual refreshed history: ID21 exact Hello E29 World review once beside original1; independent full preservation passes.
11. Foundation/consumer-window section divider.
12. First caller-only characterization did not satisfy actual Foundation schema/API acceptance; preserve its failure boundary.
13. Corrected real Foundation expansion/backfill/API with80 successful legacy greetings and84 matching rows after expansion.
14. Native deploy SQL and exact mapping/ZIP inputs acquired in the full manual.
15. Hello maintenance/interruption/native recovery while World keeps reading/writing; actual finite overlap8/32.
16. Mixed Hello2.0/World1.1 real calls operate before World migrates.
17. World maintenance/interruption/native recovery while Hello keeps reading/writing; actual finite overlap16/24.
18. Preservation/handover section divider.
19.369 history/369 details/368 requests; original four rows/configuration unchanged; duplicate refusal and native repeat0 changesets.
20. Actual running829003 Installed components2.0.0; gallery also shows retained defaults/blank prefixes/original IDs1–4.
21. Questions/closing with distinct targets and immutable page/Foundation/Hello/World release identities for E.30.

## Presentation and evidence verification

The final deck uses actual application captures, editable text/native bullets and Courier code. [Final package/layout/font/import receipt](tests/deck-validation-handover-v6.json) qualifies the saved artifact. Every final slide is rendered; changed/new slides and closing are inspected at1280×720 and all unchanged slides are checked against the earlier full-size review, with the full ordered overview inspected for flow/page numbering. Speaker notes retain execution/capture sources. PowerPoint application rendering is not claimed. Current gallery/manual/publication checks and the YOLO demonstration decision are recorded in the handover/audit before closure.

## Complete end-to-end operating sequence

# Transfer and run the Hello/World partner update

**Verified execution: native delivery, separate migration windows and exact browser greeting.** This lesson continues the [E.28 receiving-PR manual](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e28/) and the [E.27/E.27.1 transfer lesson](https://rstyczynski.github.io/APEX_CICD/repo_interchange/). It carries the real project [Hello/World application](../../apex/f810001/install.sql) through a partner page transfer, native receiving release and separate Hello/World migration windows. [PBI-129](../../BACKLOG.md#pbi-129-replay-the-foundation-migration-across-partner-repositories) and [PLAN E.29](../../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) own acceptance. [Design](sprint_E.29_design.md) owns implementation choices. [Tests](sprint_E.29_tests.md) and [requirements](sprint_E.29_requirements_evidence.md) distinguish real observations from pending work.

Switch between [CLI](sprint_E.29_user_manual.html?mode=cli) and [VS Code](sprint_E.29_user_manual.html?mode=vscode) at shared checkpoints. Use the [demonstration](sprint_E.29_increment_demo.md), [handover](sprint_E.29_handover.md), [screenshot gallery](screenshots/index.html) and [chat archive](chat/index.html). The original gallery contains 39 captures, including the original/updated Home, one submit/success, exact refreshed greeting and migrated versions/configuration/original history. The [authenticated execution record](tests/browser-acceptance.md) and independent SQL logs qualify the application behavior. The user completed the earlier password change and updated the existing local record; no agent credential change or authentication bypass occurred. The original [graphical execution record](tests/vscode-graphical-replay.md) documents the receiving pick. The illustrated steps below follow the fresh post-closure replay.

**Choose your route.** Chapters 1–3 replay the transfer locally. Chapters 4–7 identify and verify five native release packages. Database-changing blocks in chapters 4–8 are for a separate, freshly provisioned lab with the sprint’s roles, IDs and mappings. The retained migration app 829003 and browser app 829004 already contain the results. For those apps, start with the read-only inspection in chapter 9.

::: {.cli}

[Go to the retained-app inspection in CLI mode](sprint_E.29_user_manual.html?mode=cli#resume-the-prepared-before-and-after-browser-case).

:::

::: {.vscode}

[Go to the retained-app inspection in VS Code mode](sprint_E.29_user_manual.html?mode=vscode#resume-the-prepared-before-and-after-browser-case).

:::

## From partner pull request to running app {#reviewed-release-path}

In E.28, the receiving team reviewed a SQL change before merging it into its own `main`. Here you use the same process for the Hello/World Home page. Cherry-pick the 2.x page change onto a branch in the 1.x repository and open a **receiving pull request** into 1.x `main`. The diff shows the proposed page change, and the required **receiving-native** check verifies the current merge candidate with SQLcl PROJECT. After the check passes and the maintainer reviews the candidate, the merge puts the approved change on the receiver’s `main`. [E.28 introduction to receiving pull requests](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/#receiving-pr-introduction)

A **Git tag** gives a specific commit a release name. Here `v1.2.0` identifies the receiving release commit on 1.x `main` that contains the reviewed Home-page change. A **GitHub release** publishes downloadable assets for that tag, including the native SQLcl PROJECT package `e29-1.2.0.zip`. You verify that the downloaded package comes from the tagged revision, deploy it through SQLcl, then use **Save partner greeting** and refresh Greeting history to confirm the exact text. That completes the path from the proposed change to the running app.

Use the BUG-69 replay releases below for any new deployment. They descend from the original sprint releases and add native changesets that use the ID returned by the history insert. Existing release tags and original browser screenshots identify the sprint run. The new packages have their own Git tags and verification receipts.

- Unchanged Home and legacy contract: [`training-bug69-legacy`](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-legacy), native version 1.1.4.
- Reviewed Home update: [`training-bug69-page`](https://github.com/rstyczynski/APEX_CICD_E.29/releases/tag/training-bug69-page), native version 1.2.1.
- Foundation expansion: [`training-bug69-foundation`](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-foundation), native version 2.0.2.
- Hello cutover: [`training-bug69-hello`](https://github.com/rstyczynski/APEX_CICD_E.29/releases/tag/training-bug69-hello), native version 2.0.1.
- World cutover: [`training-bug69-world`](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-world), native version 2.0.3.

[BUG-69 verification](sprint_E.29_tests.md#bug-69-greeting-identity-verification) records qualification. The Foundation, Hello and World contract versions remain 1.1.0 or 2.0.0 as shown in the individual migration checkpoints.

## 1. Prepare the exact application and toolchain

The receiver is [APEX_CICD_E.29](https://github.com/rstyczynski/APEX_CICD_E.29); the partner is [APEX_CICD_E.29_Foundation_2x](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x). Both are public synthetic training repositories. Progress stays in APEX_CICD. The E.28 handoff uses the merged [1.x receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1) and [2.x source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2). The new native source derives from the actual root app/schema, rather than relabeling E.28's plain SQL fixture as a deployed APEX app.

Native replay uses the local Oracle 23.26.3/APEX 24.2 host, Java 21 and qualified SQLcl **25.4.1.0, build 25.4.1.022.0618**. The selected Git state's `.dbtools/project.config.json` must agree with the executing release. Read the actual release/build before every native operation. A newer executable or manually edited version field does not qualify it. [Oracle PROJECT documentation](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/project.html) defines native export, stage, verify, release, packaging and deployment. Use slashless staging branches because this pinned client has an observed slash-path verification defect.

The original app's E1 release-authority initialization hook and VERIFIER-only restriction were removed only in the isolated copy. The task owns E29_AUTHOR, target E29_QUALIFIED and app 829003 in the existing E1_DEV_C workspace. Earlier installations remain intact. The original app's displayed build label, whole PROJECT artifact version and independently installed component contract versions are separate identities. Inspect the component registry for Hello/World 1.1.0 or 2.0.0.

### Explain the single-invocation helper

`sprint-work/E.29/native.py` performs one visible SQLcl invocation. It requires compatible `.dbtools/project.config.json` in the selected checkout and verifies the pinned executable before reading transient role credentials from the operator-supplied `E29_TRANSIENT_INPUT` outside the checkout. It creates a private temporary script/home, connects the selected role, runs the displayed SQL and saves redacted stdout/stderr. Native error diagnostics, nonzero summaries and timeouts refuse acceptance even when SQLcl itself exits zero. It removes its temporary files. It does not sequence a release or replace SQLcl PROJECT. Positional `--sql-argument` values go to SQLcl's native script parameters. GitHub jobs use declared repository secrets and RUNNER_TEMP instead.

### Get the progress checkout

Complete the [Foundation prerequisites](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/) for Bash, Git, GitHub CLI, Python 3 and Podman in either mode. Keep this Bash session open through chapter 8. The progress repository supplies the SQL and validation helpers. The two Foundation repositories supply the application sources. The sparse checkout below retrieves the operating files without the archived chat. Choose a new exercise folder for each replay.

```bash
set -e
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-lesson.XXXXXX")
git clone --depth 1 --filter=blob:none --sparse --branch main \
  https://github.com/rstyczynski/APEX_CICD.git "$E29_WORK/progress"
cd "$E29_WORK/progress"
git sparse-checkout set --no-cone '/sprint-work/E.29/' '/progress/E.29/tests/' '/docs/training/scripts/'
E29_PROGRESS=$(git rev-parse --show-toplevel)
printf 'Exercise folder: %s\n' "$E29_WORK"
```

::: {.vscode}

### Set up the training window

Open the Command Palette with **⇧⌘P** on macOS or **Ctrl+Shift+P** on Windows/Linux. Select **Profiles: New Profile…**.

![Select New Profile.](screenshots/steps/setup-create-profile-command.png)

Name the profile **Foundation Transfer Training**, set **Copy from** and its content sources to **None**, and choose **Create**.

![Empty training profile and Create button.](screenshots/steps/setup-profile-form.png)

Choose **Profiles: New Window with Profile…** and select **Foundation Transfer Training**.

![Open the profile window.](screenshots/steps/setup-window-command.png)

![Choose the training profile.](screenshots/steps/setup-select-profile.png)

Choose **Preferences: Color Theme**, then **Dark Modern**.

![Color Theme command.](screenshots/steps/theme-command.png){style="--preview-width: 55.74%"}

![Dark Modern theme in the picker.](screenshots/steps/theme-picker.png){style="--preview-width: 55.74%"}

Choose **View: Show Extensions**, search for `@builtin git` and check for **Git — Git SCM Integration**. E.29 uses the built-in Source Control Graph. The [shared beginner setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/?mode=vscode#prepare-vs-code-for-the-exercises) also covers the extensions used in the other Foundation lessons.

![Show Extensions.](screenshots/steps/extensions-command.png){style="--preview-width: 55.74%"}

![Built-in Git and Git Base in the training window.](screenshots/steps/builtin-git.png){style="--preview-width: 27.78%"}

Keep the original Bash session open to run the shared commands. If you prefer an integrated terminal, open the progress checkout from that Bash session using `code --new-window --profile "Foundation Transfer Training" "$E29_PROGRESS"`. Keep that window for the terminal while the other training window displays the application repositories.

![The scoped E.29 progress checkout is open in the isolated training window.](screenshots/steps/e29-progress-workspace.png)

In the progress window, open the Command Palette, choose **Create New Terminal (With Profile)**, and select a Bash profile. The terminal starts in the progress checkout.

![The Command Palette offers Create New Terminal with Profile.](screenshots/steps/e29-bash-command.png)

![The terminal profile picker shows the selected Bash profile.](screenshots/steps/e29-bash-profile.png)

Run the following setup in that terminal. Use the printed path to confirm that the terminal is at the progress checkout.

```bash
cd "$(git rev-parse --show-toplevel)"
test -f sprint-work/E.29/native.py
E29_PROGRESS=$PWD
E29_WORK=$(dirname "$E29_PROGRESS")
set -e
printf '%s\n' "$E29_PROGRESS"
```

![The actual integrated Bash terminal shows the progress-root check and resulting checkout path.](screenshots/steps/e29-bash-ready.png)

:::

::: {.cli}

### Clone the 1.x receiver

```bash
git clone https://github.com/rstyczynski/APEX_CICD_E.29.git "$E29_WORK/APEX_CICD_E.29"
```

:::

::: {.vscode}

### Clone the 1.x receiver

In the Command Palette select **Git: Clone**.

![Git: Clone in the Command Palette.](screenshots/steps/clone-command.png){style="--preview-width: 55.74%"}

Enter the receiver URL `https://github.com/rstyczynski/APEX_CICD_E.29.git` and confirm **Clone from URL**.

![The 1.x receiver URL.](screenshots/steps/receiver-url.png){style="--preview-width: 55.74%"}

Choose the exercise folder printed by Bash as the parent. VS Code appends the repository name.

![Select the parent directory for the receiver.](screenshots/steps/receiver-destination.png){style="--preview-width: 55.74%"}

If the clone does not open automatically, choose **File: Open Folder...** in the isolated training window and select the new **APEX_CICD_E.29** folder.

![Open Folder in the Command Palette.](screenshots/steps/e29-open-receiver-command.png)

![The folder picker is at the disposable E.29 receiver clone.](screenshots/steps/e29-open-receiver-folder.png)

Check that Explorer shows **APEX_CICD_E.29**.

![The freshly cloned 1.x receiver in Explorer.](screenshots/steps/receiver-open.png){style="--preview-width: 27.78%"}

:::

In either mode, set a synthetic committer identity in the exercise clone. This applies to the cherry-pick and amend without changing your personal Git configuration.

```bash
git -C "$E29_WORK/APEX_CICD_E.29" config --local user.name 'Foundation training'
git -C "$E29_WORK/APEX_CICD_E.29" config --local user.email 'foundation-training@example.invalid'
```

**Checkpoint:** source capture and delivery use the selected state's qualified native client. Fetching a partner history changes no target application.

## 2. Select the actual Home-page change

On the 2.x sender, `training/e29/page` changes the Home title to **Hello/World - partner update** and the submit control from **Create greeting** to **Save partner greeting**. The classic source and readable YAML change together. The underlying Save greeting snapshot PL/SQL process still calls `lab_runtime.record_greeting` and writes the actual immutable Greeting history. Review that process, rather than assuming a button-label change proves persistence.

::: {.cli}

### Replay selection from the recorded receiving main

The sprint PR has already merged. This local replay starts at the historical receiving baseline `training/e29/page-base` and creates a separate exercise branch. It does not reset or republish main.

```bash
git -C "$E29_WORK/APEX_CICD_E.29" remote add partner https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git
git -C "$E29_WORK/APEX_CICD_E.29" fetch origin tag training/e29/page-base
git -C "$E29_WORK/APEX_CICD_E.29" fetch partner main
git -C "$E29_WORK/APEX_CICD_E.29" fetch partner tag training/e29/page
git -C "$E29_WORK/APEX_CICD_E.29" switch -c rehearse-page training/e29/page-base
git -C "$E29_WORK/APEX_CICD_E.29" cherry-pick -x training/e29/page
git -C "$E29_WORK/APEX_CICD_E.29" diff training/e29/page-base HEAD -- src
git -C "$E29_WORK/APEX_CICD_E.29" log -1 --format=full
```

:::

::: {.vscode}

### Select and attribute the same source in Source Control Graph

In the receiver window, select **Git: Add Remote** from the Command Palette.

![Add Remote in the receiver.](screenshots/steps/remote-command.png){style="--preview-width: 55.74%"}

Enter `https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git` as the remote URL.

![The 2.x sender URL entered as a remote.](screenshots/steps/remote-url.png){style="--preview-width: 55.74%"}

Name the remote **partner** and press Enter.

![The remote name partner.](screenshots/steps/remote-name.png){style="--preview-width: 55.74%"}

Choose **Git: Fetch From All Remotes**. Git downloads partner history into the receiver.

![The fetch command in VS Code.](screenshots/steps/fetch-command.png){style="--preview-width: 55.74%"}

Select **Source Control: Focus on Graph View**. Locate the receiving baseline row, **ci: verify receiving candidates with the qualified native PROJECT toolchain**.

![The built-in Source Control Graph command.](screenshots/steps/graph-command.png){style="--preview-width: 55.74%"}

Select the baseline row and open its context menu (Shift+F10 or right-click). Confirm that the row carries the `training/e29/page-base` tag. On that same row select **Create Branch…**.

![Commit-specific Graph menu with Copy Commit Hash and Create Branch.](screenshots/steps/baseline-actions.png){style="--preview-width: 25.09%"}

Name the branch **receive-partner-page** and press Enter.

![The new receiving branch name.](screenshots/steps/branch-name.png){style="--preview-width: 55.74%"}

Check the branch label on the baseline before picking.

![The receiving branch at the historical baseline.](screenshots/steps/receiving-branch.png)

Use the Graph reference picker next to **Graph**, filter for **partner/main**, select it and confirm **OK**.

![The partner/main remote branch in the graph filter.](screenshots/steps/partner-filter.png){style="--preview-width: 55.74%"}

Find **feat: show the partner Home update and Save partner greeting control** in that history. Confirm that the row carries `training/e29/page`. Select **Copy Commit Hash** to capture its full ID, then choose **Cherry Pick**.

![Source commit menu with Cherry Pick and Copy Commit Hash.](screenshots/steps/pick-menu.png){style="--preview-width: 25.09%"}

The native pick needs its source trailer. Select **Git: Commit Staged (Amend)**.

![Amend the new local pick.](screenshots/steps/amend-command.png){style="--preview-width: 55.74%"}

Keep the subject, add a blank line and append `(cherry picked from commit ID)`. Replace `ID` with the full source commit ID you copied from the row tagged `training/e29/page`. Choose **Commit** at the bottom of the editor.

![Commit message with the full source trailer.](screenshots/13-vscode-source-trailer.png){style="--preview-width: 41.67%"}

![Commit the edited message.](screenshots/steps/amend-button.png){style="--preview-width: 25.79%"}

Choose **Save** if VS Code asks to save COMMIT_EDITMSG.

![Save the amended message.](screenshots/steps/save-message.png){style="--preview-width: 41.67%"}

In the Graph reference picker select **receive-partner-page** and confirm.

![Select the receiving rehearsal branch.](screenshots/steps/receiver-filter.png){style="--preview-width: 55.74%"}

Expand the commit carrying the receiving branch label. Inspect its two files.

![The receiving pick and changed files.](screenshots/steps/picked-files.png)

Select **p00001.yaml** to inspect the Home title and submit control against the parent.

![The actual receiving YAML comparison.](screenshots/steps/picked-diff.png){style="--preview-width: 61.30%"}

The [earlier replay](tests/vscode-graphical-replay.md) also records the readable full comparison.

![The title and control changes together.](screenshots/vscode-replay-page-diff.png)

:::

In the progress shell, fetch the two training tags from the receiver and run these checks for either mode. The expected parent is the full historical baseline, the source trailer matches the sender, and the source tree matches the reviewed pick.

```bash
receiver="$E29_WORK/APEX_CICD_E.29"
git -C "$receiver" fetch origin tag training/e29/page-base tag training/e29/page-pick
test "$(git -C "$receiver" rev-parse HEAD^)" = "$(git -C "$receiver" rev-parse training/e29/page-base)"
git -C "$receiver" fetch partner tag training/e29/page
source_commit=$(git -C "$receiver" rev-parse 'training/e29/page^{commit}')
git -C "$receiver" log -1 --format=%B | grep -Fx "(cherry picked from commit ${source_commit})"
git -C "$receiver" diff --exit-code training/e29/page-pick HEAD -- src
git -C "$receiver" diff --name-only HEAD^ HEAD
```

**Checkpoint:** [Receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1) contains the selected Home change and native receiving delivery corrections. The source trailer and [review receipt](tests/page-pr-reviewed.json) identify the source, base, head and tested candidate. A local replay establishes selection only.

## 3. Review the current candidate and native refusal/recovery

GitHub Actions checks the temporary proposed merge with a fresh Oracle service, pinned SQLcl download/checksum and a real connection for native filter validation. The check tests native source/distribution correspondence and snapshots. Actual APEX deployment, persisted greeting behavior and maintenance traffic have separate local Oracle/browser evidence. Native branch protection requires **receiving-native**, including administrators and an up-to-date candidate. Developer and receiving-maintainer responsibilities run serially under delegated YOLO authority; no independent-person approval is claimed.

::: {.cli}

### Inspect the actual PR and check records

```bash
gh pr view 1 --repo rstyczynski/APEX_CICD_E.29
gh pr diff 1 --repo rstyczynski/APEX_CICD_E.29
gh pr checks 1 --repo rstyczynski/APEX_CICD_E.29
gh run view 47939948631 --repo rstyczynski/APEX_CICD_E.29 --log
```

:::

::: {.vscode}

### Inspect review and enforcement in GitHub

Open [PR #1](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1) directly in Chrome, as in the actual native browser review. Inspect **Commits**, **Files changed**, the developer scenarios and refreshed maintainer review. In **Checks**, inspect the native log's tested candidate and client/build. Return to the merge area and compare the retained failed and recovered states. Current green checks cannot reconstruct the missing graphical capture of the earlier refusal. The [native browser review](tests/github-native-review.md) records inspection of the actual merged PR, source trailer, diff and historical failed/passing jobs.

![Files changed shows the Home title and submit control.](screenshots/receiving-pr-page-diff.png)

![Commits shows the chosen source and the receiving attribution.](screenshots/receiving-pr-source-origin.png){style="--preview-width: 44.24%"}

![Checks shows the required receiving-native job.](screenshots/receiving-pr-checks.png)

![Actual merged receiving PR preserves the source and receiving pick identities.](screenshots/receiving-pr-overview.png)

![Actual failed native run shows the missing active connection.](screenshots/receiving-native-connection-error.png)

![Actual corrected receiving-native job succeeds with zero native verification errors.](screenshots/receiving-native-success.png)

:::

**Checkpoint:** run **47939735172** failed because native filter verification had no database connection. GitHub refused the merge on this same PR. The corrected connection and native mapping candidate passed **47939948631**, then review refreshed before merge. [Refused merge](tests/blocked-merge.log), [review](tests/page-review.md), [failed run](tests/hosted-47939735172.log) and [corrected run](tests/hosted-47939948631.log) preserve the observations. The mapping fix makes the modifiable native installer consume DEFAULTS_FILE, following [Oracle's target-mapping procedure](https://www.oracle.com/a/tech/docs/apex-lifecycle-management-v3.pdf). The source merged first; [PR #2](https://github.com/rstyczynski/APEX_CICD_E.29/pull/2) then froze native release metadata on main.

## 4. Deploy the reviewed page and verify its greeting

For a fresh deployment, use `training-bug69-legacy` for the unchanged Home and `training-bug69-page` for the reviewed update. The original qualification used partner `v1.1.3` and receiver `v1.2.0`. [Original baseline receipt](tests/qualified-baseline-artifact.json) · [Original page receipt](tests/page-artifact.json). Both early consumer contracts are 1.1.0.

::: {.cli}

### Acquire the partner checkout for the baseline release

```bash
git clone https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git "$E29_WORK/APEX_CICD_E.29_Foundation_2x"
git -C "$E29_WORK/APEX_CICD_E.29" switch --detach training-bug69-page
git -C "$E29_WORK/APEX_CICD_E.29_Foundation_2x" switch --detach training-bug69-legacy
```

:::

::: {.vscode}

### Inspect the original release tags in VS Code

The following screenshots show the original sprint tags. Use the corrected tags in the shared download and deployment commands that follow this inspection.

In the receiver status bar click the branch name. Type **v1.2.0** and select that release tag.

![Receiving page release v1.2.0.](screenshots/steps/receiver-tag.png){style="--preview-width: 55.74%"}

Open Quick Open (⌘P or Ctrl+P), enter **.dbtools/project.config.json**, and select the file.

![The selected project configuration file.](screenshots/steps/metadata-picker.png){style="--preview-width: 55.74%"}

![The tagged receiver project metadata.](screenshots/steps/receiver-metadata.png){style="--preview-width: 61.30%"}

Use **Git: Clone** again, now for the partner release checkout.

![Clone the release repository at its first use.](screenshots/steps/partner-clone-command.png){style="--preview-width: 55.74%"}

Enter `https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git`.

![Partner repository to clone for the baseline release.](screenshots/steps/partner-clone-url.png){style="--preview-width: 55.74%"}

Select the same exercise parent so both release checkouts sit beside progress.

![Destination for the partner release checkout.](screenshots/steps/partner-destination.png){style="--preview-width: 55.74%"}

Open the cloned folder. Confirm **APEX_CICD_E.29_Foundation_2x** in Explorer.

![Explorer shows the partner release checkout.](screenshots/steps/partner-open.png){style="--preview-width: 27.78%"}

Click the branch name in its status bar and choose **v1.1.3**.

![Original partner baseline release v1.1.3.](screenshots/steps/baseline-tag.png){style="--preview-width: 55.74%"}

:::
### Verify and download the page releases

In either mode, run the shared Bash commands from the progress checkout. Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29"
out="$repo/artifact"
mkdir -p "$out"
git -C "$repo" fetch origin tag training-bug69-page
gh release download training-bug69-page --repo rstyczynski/APEX_CICD_E.29 --dir "$out"
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-page^{commit}')"
(cd "$out" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.29/verify_artifact.py "$repo" training-bug69-page "$out/e29-page-bug69-1.2.1.zip" "$out/verified.json"
```

```bash
repo="$E29_WORK/APEX_CICD_E.29_Foundation_2x"
out="$repo/artifact"
mkdir -p "$out"
git -C "$repo" fetch origin tag training-bug69-legacy
gh release download training-bug69-legacy --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$out"
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-legacy^{commit}')"
(cd "$out" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.29/verify_artifact.py "$repo" training-bug69-legacy "$out/e29-baseline-bug69-1.1.4.zip" "$out/verified.json"
```

### Prepare a fresh Oracle and APEX training target

### Prepare the native toolchain for database checks

Complete [Foundation prerequisites · Provision the local Oracle and APEX lab](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup) before native replay. Use the tool cache path exported there in this terminal. From the progress checkout root, check the lab before creating the exercise role.

```bash
bash docs/training/scripts/setup-apex-lab.sh --check
```

Continue when you see `APEX_TRAINING_LAB_READY`. If the check refuses, return to the [shared lab readiness instructions](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-check). The native helper also checks the selected checkout's SQLcl metadata before accessing the exercise role input.

The preparation helper checks that the target schema and application ID are unused and that the workspace exists. It uses the container’s local SYSDBA interface for platform provisioning only, grants the new schema the limited object privileges for the exercise and adds that schema to the workspace. It generates a password for the new role and writes it to a new mode-0600 file outside the checkout. Native operations then connect as that role. The helper exits on an existing target or input file. Provision from the progress checkout root after obtaining the operating files in chapter 1.

```bash
mkdir -p "$E29_WORK/private"
chmod 700 "$E29_WORK/private"
export E29_TRANSIENT_INPUT="$E29_WORK/private/replay-role.json"
python3 sprint-work/E.29/prepare_replay.py e29-migration
```

For the separate browser route, use `e29-browser` with its own new private input file. E.30 uses `e30-patch` or `e30-migration` with one new private input per target. The defaults match the mappings printed in the relevant chapters. The optional schema and application-ID flags are for separately qualified mappings and assertions. If provisioning fails, the helper removes its new role-file reservation. After a provisioning interruption, have the lab operator inspect the named schema and app ID before retrying.


### Explain native deployment before invoking it

The complete generic deployment SQL is shown below. SQLcl substitutes its two native script arguments: the mapping path and native ZIP path. The native installer reads the mapping with its declared Liquibase defaults-file option; native APEX_APPLICATION_INSTALL performs workspace/schema/application/alias remapping. PROJECT owns extraction, changelog execution and packaging semantics. The script does not reset data or manually execute migration fragments. Stop on failure and inspect the native log and actual target. An apparently successful migration log did not qualify the first unmapped target, so the independent inventory is required.

```sql
set define on
-- Positional parameters are supplied by the single SQLcl invocation.
define DEFAULTS_FILE = '&1'
project deploy -file &2
```

### Deploy the baseline only on the prepared replay target

**Fresh migration target only.** Continue with database-changing commands only on a separately provisioned lab with a clean E29_QUALIFIED schema and app ID 829003 available. On the retained host use the package inspection steps through chapter 7 and the read-only route in chapter 9. The mapping below is the nonsecret 829003 mapping supplied with this exercise. All native blocks run from the progress shell in both modes.

```bash
E29_MAPPING="$E29_PROGRESS/progress/E.29/tests/qualified-mapping.properties"
```

The following read-only guard checks the session user, application ID and existing application tables. It refuses the retained migration database before any installation. The setup engineer must supply a separate clean lab for this optional replay.

```sql
set serveroutput on
declare
  existing_objects number;
  existing_apps number;
begin
  if sys_context('USERENV', 'SESSION_USER') <> 'E29_QUALIFIED' then
    raise_application_error(-20410, 'Expected the isolated E29_QUALIFIED migration user');
  end if;
  select count(*) into existing_objects from user_objects
   where object_name in ('GREETING_HISTORY', 'E29_REQUESTS', 'LAB_COMPONENTS');
  select count(*) into existing_apps from apex_applications where application_id = 829003;
  if existing_objects > 0 or existing_apps > 0 then
    raise_application_error(-20411, 'Migration target is already installed. Use chapter 9 for retained apps.');
  end if;
  dbms_output.put_line('E29_EMPTY_MIGRATION_TARGET');
end;
/
```

```bash
(
  set -eu
  test -f "$E29_WORK/APEX_CICD_E.29_Foundation_2x/.dbtools/project.config.json"
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/manual-empty-migration-target.sql "$E29_WORK/empty-migration-target.log" --role target
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/before-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/e29-baseline-bug69-1.1.4.zip
)
```

Open the target before updating it. Then deploy the selected receiving page:

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/native-deploy.sql "$E29_WORK/page-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/e29-page-bug69-1.2.1.zip
```

### Prepare distinct browser input without changing defaults

The following real inserts prepare optional choices, not a greeting submission. Defaults stay unchanged. Run once on the owned replay target and retain its output; an existing choice means inspect the prior run rather than inserting another copy.

```sql
set serveroutput on
insert into hello_entries(entry_text) values('Hello E29');
insert into world_entries(entry_text) values('World review');
commit;
select entry_id,entry_text from hello_entries where entry_text='Hello E29';
select entry_id,entry_text from world_entries where entry_text='World review';
select count(*) existing_matching_greetings from greeting_history where greeting_text='Hello E29 World review';
```

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/prepare-browser-choices.sql "$E29_WORK/browser-choices.log" --role target
```

### Shared browser checkpoint — verified controlled replay

The full before/deploy/after/one-submit/refresh sequence is executed on separate app829004 in chapter9 as detailed below. Its original Home shows **Create greeting**. After receiving v1.2.0, the browser title is **Hello/World - partner update** and the actual control is **Save partner greeting**. Selecting **Hello E29** and **World review**, submitting once and reloading Greeting history produces exact **Hello E29 World review**, actual greeting ID21, exactly once beside original ID1. The breadcrumb H1 remains unchanged. [Actual browser/native record](tests/browser-acceptance.md) and [independent readback](tests/visual-browser-readback.log) preserve the result.

Qualified829003 remains the migration evidence target; it is not reset or given another browser greeting for this replay. Native before/after inventories support metadata/data checks but do not replace the actual browser observation. Both targets are already exercised: do not replay completed write-bearing steps merely to refresh evidence. Chapter9 provides the complete controlled sequence, actual captures and read-only recheck.

## 5. Preserve the baseline and upgrade the real Foundation

The [E.14 journey](../E.14/sprint_E.14_increment_demo.md) supplied the separate-window/recovery scenario. E.29 uses the actual app schema and independently produced native releases. The bridge's legacy and template paths call the actual lab_runtime persistence API, retain configuration and identify successful consumer requests. Per-consumer maintenance rejects the migrating consumer while the other can write and read back committed greetings. The finite workload below is an experiment, not an unlimited availability guarantee or production fencing qualification.

### Establish the actual 1.1 contract boundary

The accepted baseline is the corrected partner **training-bug69-legacy** (superseding v1.1.3 for new replay). The first 1.1.2/target-829002 migration attempt only characterized caller switches and did not perform the inherited Foundation schema/API transition. It cannot qualify R29-3/4. The corrected target 829003 starts with a real arbitrary-text legacy overload and no Foundation 2 schema/template implementation. The complete baseline bridge is:

The runtime package preserves the APEX-facing text function and exposes the inserted history ID to the legacy and typed writers.

```sql
-- E.29 runtime package. Keep the text-only function for the APEX page
-- and callers that do not need the generated history key.
create or replace package lab_runtime authid definer as
    procedure assert_ready;

    function record_greeting (
        p_hello_id number default null,
        p_world_id number default null
    ) return varchar2;

    procedure record_greeting_with_id (
        p_greeting out varchar2,
        p_greeting_id out number,
        p_hello_id number default null,
        p_world_id number default null
    );

end;
/

create or replace package body lab_runtime as

    procedure assert_ready is
        v_state varchar2(20);
        n       number;
    begin
    -- Serializes admitted mutations with the transition into maintenance.
        select
            state
        into v_state
        from
            lab_state
        where
            state_key = 'Application'
        for update nowait;

        if v_state <> 'ready'
        or v_state is null then
            raise_application_error(-20300, 'Application is unavailable: assembly or maintenance');
        end if;

        select
            count(*)
        into n
        from
            lab_state
        where
            state_key in ( 'Foundation', 'Hello', 'World' )
            and state = 'ready';

        if n <> 3 then
            raise_application_error(-20301, 'A required component is unavailable');
        end if;
        select
            count(*)
        into n
        from
            lab_components
        where
                installed = 1
            and component in ( 'Foundation', 'Hello', 'World' )
            and version in ( '1.1.0', '2.0.0' );

        if n <> 3 then
            raise_application_error(-20302, 'Unsupported installed component versions');
        end if;
    end;

    procedure record_greeting_with_id (
        p_greeting out varchar2,
        p_greeting_id out number,
        p_hello_id number default null,
        p_world_id number default null
    ) is

        h_id     number;
        w_id     number;
        h_text   varchar2(100 char);
        w_text   varchar2(100 char);
        h_prefix varchar2(30 char);
        w_prefix varchar2(30 char);
        who      varchar2(255 char) := coalesce(apex_application.g_user,
                                           sys_context('USERENV', 'SESSION_USER'));
    begin
        assert_ready;
        if who is null
           or upper(who) in ( 'NOBODY', 'APEX_PUBLIC_USER', 'ANONYMOUS' ) then
            raise_application_error(-20303, 'An authenticated user is required');
        end if;

        execute immediate 'select e.entry_id,e.entry_text,c.prefix from hello_entries e cross join hello_config c where c.config_id=1 and e.entry_id=coalesce(:id,c.default_entry_id) and e.active=''Y'''
        into
            h_id,
            h_text,
            h_prefix
            using p_hello_id;
        execute immediate 'select e.entry_id,e.entry_text,c.prefix from world_entries e cross join world_config c where c.config_id=1 and e.entry_id=coalesce(:id,c.default_entry_id) and e.active=''Y'''
        into
            w_id,
            w_text,
            w_prefix
            using p_world_id;
        p_greeting := h_prefix
                    || trim(h_text)
                    || ' '
                    || w_prefix
                    || trim(w_text);

        insert into greeting_history (
            hello_entry_id,
            world_entry_id,
            hello_text,
            world_text,
            hello_prefix,
            world_prefix,
            greeting_text,
            actor
        ) values ( h_id,
                   w_id,
                   trim(h_text),
                   trim(w_text),
                   h_prefix,
                   w_prefix,
                   p_greeting,
                   who )
        returning greeting_id into p_greeting_id;
    exception
        when no_data_found then
            raise_application_error(-20304, 'Select active Hello and World entries or configure active defaults');
    end;

    function record_greeting (
        p_hello_id number default null,
        p_world_id number default null
    ) return varchar2 is
        greeting varchar2(261 char);
        greeting_id number;
    begin
        record_greeting_with_id(greeting, greeting_id, p_hello_id, p_world_id);
        return greeting;
    end;

end;
/
```

```sql
create or replace package e29_bridge authid definer as
 procedure legacy_write(p_component varchar2,p_request varchar2);
 procedure legacy_write(p_component varchar2,p_request varchar2,p_message varchar2);
 procedure template_write(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list);
 function read_message(p_request varchar2) return varchar2;
end;
/
create or replace package body e29_bridge as
 procedure save_message(c varchar2,r varchar2,explicit_message varchar2 default null) is
  m number; v varchar2(261); n number; gid number;
  hi number; wi number; ht varchar2(100); wt varchar2(100); hp varchar2(30); wp varchar2(30);
  actor_name varchar2(255):=coalesce(apex_application.g_user,sys_context('USERENV','SESSION_USER'));
 begin
  savepoint e29_request;
  select maintenance into m from e29_consumers where component=c;
  if m<>0 then raise_application_error(-20201,'component maintenance'); end if;
  select count(*) into n from e29_requests where request_id=r;
  if n<>0 then raise_application_error(-20202,'duplicate request'); end if;
  if explicit_message is null then
   lab_runtime.record_greeting_with_id(v,gid);
  else
   lab_runtime.assert_ready;
   if length(explicit_message)>261 or trim(explicit_message) is null then raise_application_error(-20204,'invalid legacy text'); end if;
   select e.entry_id,e.entry_text,c.prefix into hi,ht,hp from hello_entries e join hello_config c on c.default_entry_id=e.entry_id where c.config_id=1 and e.active='Y';
   select e.entry_id,e.entry_text,c.prefix into wi,wt,wp from world_entries e join world_config c on c.default_entry_id=e.entry_id where c.config_id=1 and e.active='Y';
   v:=explicit_message;
   insert into greeting_history(hello_entry_id,world_entry_id,hello_text,world_text,hello_prefix,world_prefix,greeting_text,actor)
    values(hi,wi,ht,wt,hp,wp,v,actor_name)
    returning greeting_id into gid;
  end if;
  insert into e29_requests values(r,c,'legacy',gid,v);
 exception when others then rollback to e29_request; raise;
 end;
 procedure legacy_write(p_component varchar2,p_request varchar2) is begin save_message(p_component,p_request); end;
 procedure legacy_write(p_component varchar2,p_request varchar2,p_message varchar2) is begin
  if p_message is null then raise_application_error(-20204,'legacy text required'); end if;
  save_message(p_component,p_request,p_message);
 end;
 procedure template_write(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list) is begin
  -- Native deferred binding: the Foundation 2 package arrives only in its
  -- separately staged schema/API expansion. Legacy 1.1 calls do not use it.
  execute immediate 'begin e29_foundation_v2.write_greeting(:c,:r,:t,:p); end;'
   using p_component,p_request,p_template,p_parameters;
 end;
 function read_message(p_request varchar2) return varchar2 is v varchar2(261); begin
  select h.greeting_text into v from e29_requests r join greeting_history h on h.greeting_id=r.greeting_id where r.request_id=p_request;
  return v;
 end;
end;
/
```

The following observation and absence checks establish both legacy callers, exact arbitrary text and the missing new schema/API. They also prepare distinct Hola/Mundo entries for the later structured-parameter probe, without changing defaults.

```sql
set serveroutput on
select component,version from lab_components order by component;
select application_id,owner from apex_applications where application_id=829003;
begin
 hello_consumer('baseline-hello');world_consumer('baseline-world');
 e29_bridge.legacy_write('World','legacy-text-proof','Legacy E29 arbitrary text');commit;
 if e29_bridge.read_message('legacy-text-proof')<>'Legacy E29 arbitrary text' then raise_application_error(-20275,'legacy arbitrary-text behavior'); end if;
 dbms_output.put_line('QUALIFIED_LEGACY_1_1_ARBITRARY_TEXT_PASS');
end;
/
declare n number; begin
 select count(*) into n from user_objects where object_name='E29_GREETING_DETAILS';
 if n<>0 then raise_application_error(-20276,'new schema already present at 1.1 baseline'); end if;
 dbms_output.put_line('FOUNDATION_2_SCHEMA_ABSENT_AT_BASELINE');
end;
/
```

```sql
set serveroutput on
begin
 begin
  e29_bridge.template_write('Hello','must-not-exist','configured-greeting',sys.odcivarchar2list('Hello'));
  raise_application_error(-20277,'new API unexpectedly available at old Foundation');
 exception when others then
  if sqlcode<>-6550 or instr(upper(sqlerrm),'E29_FOUNDATION_V2')=0 then raise; end if;
  dbms_output.put_line('TEMPLATE_IMPLEMENTATION_ABSENT_AT_FOUNDATION_1_1');
 end;
end;
/
insert into hello_entries(entry_text) values('Hola');
insert into world_entries(entry_text) values('Mundo');
commit;
```

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/qualified-baseline-observe.sql "$E29_WORK/legacy-boundary.log" --role target
python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/qualified-api-absence.sql "$E29_WORK/new-contract-absence.log" --role target
```

### Explain the preservation capture

On the fresh isolated baseline, this SQL copies the complete existing history and both configuration rows for later equality checks. It does not reset or delete earlier data. Existing E29_PRESERVED tables mean the capture already ran; stop and inspect rather than overwriting them.

```sql
set serveroutput on
create table e29_preserved_history as select * from greeting_history;
create table e29_preserved_hello_config as select * from hello_config;
create table e29_preserved_world_config as select * from world_config;
select count(*) original_history_rows from e29_preserved_history;
select * from e29_preserved_hello_config;
select * from e29_preserved_world_config;
```

Run once before the windows on the prepared baseline:

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/preserve-before-migration.sql "$E29_WORK/preserved-baseline.log" --role target
```

The actual capture retained four original rows and both default configurations: [execution record](tests/qualified-preserve-before.log). Source and target application IDs, installed contracts and native ZIP identities must agree with the selected experiment before continuing.

### Explain the native Foundation 2 expansion

Partner tag **training-bug69-foundation**, **e29-foundation-bug69-2.0.2.zip**, supplies the actual Foundation 2 schema and API. Its [original artifact receipt](tests/foundation-artifact.json) records the original v2.0.1 release. Full changed-source verification precedes freezing against the previous baseline; frozen structure/snapshot validation uses the recorded accepted-source branch. These corrective experimental tags live on disclosed branches of the same named partner repository. The page receiving PR still targets main, and the independent Hello/World releases retain their reviewed main lineage.

Native PROJECT installs a new JSON-backed representation, a native insert trigger and the real template/structured-entry-parameter writer. Legacy callers remain unchanged. The backfill fills only missing representation rows, then activates Foundation 2.0.0. It preserves the transferred Home page rather than reimporting an older page. The complete domain SQL and backfill are:

```sql
create table e29_greeting_details(
 greeting_id number primary key,
 template_name varchar2(30) not null,
 parameters_json clob not null check(parameters_json is json),
 greeting_text varchar2(261) not null,
 constraint e29_details_history_fk foreign key(greeting_id) references greeting_history(greeting_id)
);
create or replace trigger e29_details_capture after insert on greeting_history for each row
begin
 insert into e29_greeting_details(greeting_id,template_name,parameters_json,greeting_text)
 values(:new.greeting_id,'literal',json_object('message' value :new.greeting_text returning clob),:new.greeting_text);
end;
/
create or replace package e29_foundation_v2 authid definer as
 procedure write_greeting(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list);
end;
/
create or replace package body e29_foundation_v2 as
 procedure write_greeting(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list) is
  m number; n number; hi number; wi number; gid number; v varchar2(261); fv varchar2(30);
 begin
  savepoint e29_v2_request;
  select version into fv from lab_components where component='Foundation';
  if fv<>'2.0.0' then raise_application_error(-20270,'Foundation 2 not activated'); end if;
  select maintenance into m from e29_consumers where component=p_component;
  if m<>0 then raise_application_error(-20201,'component maintenance'); end if;
  select count(*) into n from e29_requests where request_id=p_request;
  if n<>0 then raise_application_error(-20202,'duplicate request'); end if;
  if p_template<>'configured-greeting' then raise_application_error(-20271,'unknown template'); end if;
  n:=p_parameters.count;
  if n=1 and p_parameters(1)=p_component then
   -- The existing component release selects its named configured defaults.
   -- Store the resolved structured entry parameters, never an arbitrary message.
   select default_entry_id into hi from hello_config where config_id=1;
   select default_entry_id into wi from world_config where config_id=1;
  elsif n=2 then
   hi:=to_number(p_parameters(1));wi:=to_number(p_parameters(2));
  else raise_application_error(-20272,'structured entry parameters required');
  end if;
  lab_runtime.record_greeting_with_id(v,gid,hi,wi);
  insert into e29_requests values(p_request,p_component,'template',gid,v);
  update e29_greeting_details set template_name=p_template,
   parameters_json=json_array(hi,wi returning clob),greeting_text=v where greeting_id=gid;
 exception when others then rollback to e29_v2_request; raise;
 end;
end;
/
```

```sql
merge into e29_greeting_details d using greeting_history h on(d.greeting_id=h.greeting_id)
when not matched then insert(greeting_id,template_name,parameters_json,greeting_text)
 values(h.greeting_id,'literal',json_object('message' value h.greeting_text returning clob),h.greeting_text);
declare n number; begin
 select count(*) into n from greeting_history h full outer join e29_greeting_details d on d.greeting_id=h.greeting_id where h.greeting_id is null or d.greeting_id is null or h.greeting_text<>d.greeting_text;
 if n<>0 then raise_application_error(-20273,'Foundation backfill mismatch'); end if;
 update lab_components set version='2.0.0' where component='Foundation' and version='1.1.0';
 if sql%rowcount<>1 then raise_application_error(-20274,'unexpected Foundation starting version'); end if;
end;
/
commit;
```

This separate connection exercises both old callers during actual expansion. Each pair commits and reads back its exact text. The final observation checks original history and both representations, with both consumers still at 1.1.0.

```sql
set serveroutput on
begin
 for i in 1..40 loop
  hello_consumer('foundation-hello-'||i);commit;
  world_consumer('foundation-world-'||i);commit;
  if e29_bridge.read_message('foundation-hello-'||i)<>'Hello World' or e29_bridge.read_message('foundation-world-'||i)<>'Hello World' then raise_application_error(-20280,'legacy traffic during Foundation expansion'); end if;
  dbms_output.put_line('FOUNDATION_LEGACY_PAIR:'||i||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  dbms_session.sleep(.5);
 end loop;
end;
/
```

```sql
set serveroutput on
select component,version from lab_components order by component;
select component,version,maintenance from e29_consumers order by component;
select count(*) greeting_rows from greeting_history;
select count(*) representation_rows from e29_greeting_details;
declare n number; begin
 select count(*) into n from lab_components where component='Foundation' and version='2.0.0';
 if n<>1 then raise_application_error(-20281,'Foundation 2 not installed'); end if;
 select count(*) into n from e29_consumers where version='1.1.0' and maintenance=0;
 if n<>2 then raise_application_error(-20282,'consumer moved before its window'); end if;
 select count(*) into n from greeting_history h full outer join e29_greeting_details d on d.greeting_id=h.greeting_id where h.greeting_id is null or d.greeting_id is null or d.greeting_text<>h.greeting_text;
 if n<>0 then raise_application_error(-20283,'Foundation representations differ'); end if;
 select count(*) into n from (select * from e29_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20284,'Foundation changed original history'); end if;
 select count(*) into n from e29_requests where request_id like 'foundation-%' and contract='legacy';
 if n<>80 then raise_application_error(-20285,'legacy expansion workload incomplete'); end if;
 dbms_output.put_line('REAL_FOUNDATION_2_SCHEMA_API_EXPANSION_LEGACY_CONSUMERS_PASS');
end;
/
```

### Deliver the schema/API transition through PROJECT

::: {.cli}

```bash
git -C "$E29_WORK/APEX_CICD_E.29_Foundation_2x" switch --detach training-bug69-foundation
```

:::

::: {.vscode}

To inspect the original Foundation release shown here, click the branch or tag in the partner status bar and choose **v2.0.1**. The Bash replay below downloads `training-bug69-foundation`.

![The foundation release tag in its own repository.](screenshots/steps/foundation-tag.png){style="--preview-width: 55.74%"}

Use Quick Open (⌘P or Ctrl+P) and select **package_bodies/e29_foundation_v2.sql**.

![Open the tagged foundation source.](screenshots/steps/foundation-picker.png){style="--preview-width: 55.74%"}

![The foundation SQL from the selected release.](screenshots/steps/foundation-source.png)

:::

In either mode, run the shared Bash commands from the progress checkout. Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29_Foundation_2x"
out="$repo/artifact/foundation"
mkdir -p "$out"
git -C "$repo" fetch origin tag training-bug69-foundation
gh release download training-bug69-foundation --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$out"
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-foundation^{commit}')"
(cd "$out" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.29/verify_artifact.py "$repo" training-bug69-foundation "$out/e29-foundation-bug69-2.0.2.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -eu
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/qualified-foundation-traffic.sql "$E29_WORK/foundation-legacy-traffic.log" --role target &
  E29_TRAFFIC_PID=$!
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/foundation-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/foundation/e29-foundation-bug69-2.0.2.zip
  wait "$E29_TRAFFIC_PID"
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/qualified-foundation-observe.sql "$E29_WORK/foundation-observe.log" --role target
)
```

**Checkpoint:** [actual qualification](tests/qualified-foundation-observe.log) shows Foundation 2.0.0, both consumers still 1.1.0, 84 matching greeting/representation rows and all 80 legacy requests. The native update summary describes only the selected artifact's changelog inventory. It is not a complete count of the compound target's already applied inputs. No direct SQL substitutes for PROJECT deployment, and no new technology or custom deployment control plane is used.

## 6. Migrate Hello while World remains active

The 1.x native **training-bug69-hello** release supplies Hello's template-API procedure and guarded cutover DML. Its source first enters main through [PR #3](https://github.com/rstyczynski/APEX_CICD_E.29/pull/3), then [PR #4](https://github.com/rstyczynski/APEX_CICD_E.29/pull/4) records the native release. A premature branch-only release failed final source-diff verification and was rejected. Removing one generated terminal blank line fixed a separate whitespace check, followed by fresh local/hosted native verification. Neither failure is counted as a pass.

### Explain the Hello window

The start SQL requires Hello at 1.1.0 with maintenance off, commits only Hello's maintenance flag and proves the real Hello consumer rejects with -20201. The other consumer's traffic runs in a separate connection for 100 committed write/readback pairs, with timestamps and bounded pacing. This supports an observed overlap claim only when those timestamps intersect the recorded window/deployment.

```sql
set serveroutput on
begin
 update e29_consumers set maintenance=1 where component='Hello' and version='1.1.0' and maintenance=0;
 if sql%rowcount<>1 then raise_application_error(-20229,'unexpected starting component state'); end if;
 commit;
end;
/
select component,version,maintenance,systimestamp observed_at from e29_consumers order by component;
begin begin hello_consumer('must-be-rejected-hello'); raise_application_error(-20230,'maintenance bypass'); exception when others then if sqlcode<>-20201 then raise; end if; dbms_output.put_line('MIGRATING_Hello_REJECTED_AS_EXPECTED'); end; end;
/
```

```sql
set serveroutput on
begin
 for i in 1..100 loop
  world_consumer('during-hello-'||to_char(i));
  if e29_bridge.read_message('during-hello-'||to_char(i))<>'Hello World' then raise_application_error(-20233,'unaffected readback'); end if;
  commit;
  dbms_output.put_line('UNAFFECTED:World:'||i||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  dbms_session.sleep(.5);
 end loop;
end;
/
```

The interrupted child session below changes version and writes a partial journal entry without committing, prints a known marker, then deliberately exits with rollback. Its exit belongs only to that child SQLcl invocation. Do not paste it into a working interactive session. An arbitrary failure does not qualify the recovery scenario; require its marker and the independent rollback assertions.

```sql
update e29_consumers set version='2.0.0' where component='Hello';
insert into e29_migrations values('Hello','partial');
prompt E29_EXPECTED_HELLO_INTERRUPTION
exit failure rollback
```

```sql
set serveroutput on
declare n number; begin
 select count(*) into n from e29_consumers where component='Hello' and version='1.1.0' and maintenance=1;
 if n<>1 then raise_application_error(-20231,'interrupted route escaped rollback'); end if;
 select count(*) into n from e29_migrations where component='Hello';
 if n<>0 then raise_application_error(-20232,'partial journal escaped rollback'); end if;
 dbms_output.put_line('E29_HELLO_INTERRUPTION_ROLLBACK_PASS');
end;
/
```

After the first 100 pairs complete, a separate 40-call stream spans native package application. Each call records the migrating component's maintenance/version, allowing the evidence to distinguish samples before and after cutover.

```sql
set serveroutput on
begin
 for i in 1..40 loop
  declare m number; v varchar2(20); begin
   select maintenance,version into m,v from e29_consumers where component='Hello';
   world_consumer('native-hello-'||i);
   if e29_bridge.read_message('native-hello-'||i)<>'Hello World' then raise_application_error(-20234,'native-deploy overlap readback'); end if;
   commit;
   dbms_output.put_line('NATIVE_OVERLAP:World:'||i||':'||m||':'||v||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  end;
  dbms_session.sleep(.5);
 end loop;
end;
/
```

### Explain the native Hello cutover

PROJECT deploys the complete independently released ZIP. Its new procedure calls the template API, and the complete cutover DML below requires the prepared maintenance state, records Hello 2.0.0 and clears only Hello maintenance. Native DDL commits implicitly. This experiment's interruption is deliberately in the preceding uncommitted version/journal transaction; it makes no claim that Oracle DDL or a full APEX import is atomic.

```sql
declare n number; begin
 select count(*) into n from e29_consumers where component='Hello' and maintenance=1 and version='1.1.0';
 if n<>1 then raise_application_error(-20221,'Hello window not prepared'); end if;
 update e29_consumers set version='2.0.0',maintenance=0 where component='Hello';
 update lab_components set version='2.0.0' where component='Hello';
 insert into e29_migrations values('Hello','2.0.0');
end;
/
commit;
```

### Execute the Hello sequence visibly

Download the native 1.x `training-bug69-hello` release into its own folder so its SOURCE_SHA/SHA256SUMS do not overwrite the page release's records. Inspect both before continuing. The exact native deployment SQL is in chapter 4. Use a fresh baseline target, not the already completed target.

::: {.cli}

```bash
git -C "$E29_WORK/APEX_CICD_E.29" switch --detach training-bug69-hello
```

:::

::: {.vscode}

Choose **File: Open Folder** from the Command Palette to return to the receiver checkout.

![Open a different local checkout.](screenshots/steps/folder-command.png){style="--preview-width: 55.74%"}

Select **APEX_CICD_E.29** under the exercise folder.

![Select the receiver checkout.](screenshots/steps/hello-folder.png){style="--preview-width: 55.74%"}

To inspect the original Hello release shown here, click the branch or tag in the receiver status bar and choose **v2.0.0**. The Bash replay below downloads `training-bug69-hello`.

![The hello release tag in its own repository.](screenshots/steps/hello-tag.png){style="--preview-width: 55.74%"}

Use Quick Open (⌘P or Ctrl+P) and select **procedures/hello_consumer.sql**.

![Open the tagged hello source.](screenshots/steps/hello-picker.png){style="--preview-width: 55.74%"}

![The hello SQL from the selected release.](screenshots/steps/hello-source.png)

:::

In either mode, run the shared Bash commands from the progress checkout. Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29"
out="$repo/artifact/hello"
mkdir -p "$out"
git -C "$repo" fetch origin tag training-bug69-hello
gh release download training-bug69-hello --repo rstyczynski/APEX_CICD_E.29 --dir "$out"
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-hello^{commit}')"
(cd "$out" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.29/verify_artifact.py "$repo" training-bug69-hello "$out/e29-hello-bug69-2.0.1.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -eu
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/hello-window-start.sql "$E29_WORK/hello-start.log" --role target
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/traffic-during-hello.sql "$E29_WORK/world-traffic.log" --role target &
  E29_TRAFFIC_PID=$!
  # Verify the interruption marker before recovery.
  if python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/hello-interrupt.sql "$E29_WORK/hello-interruption.log" --role target; then
    printf 'Unexpected successful interruption command\n'
    exit 1
  else
    grep -Fx E29_EXPECTED_HELLO_INTERRUPTION "$E29_WORK/hello-interruption.log"
  fi
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/hello-recovery.sql "$E29_WORK/hello-recovery.log" --role target
  wait "$E29_TRAFFIC_PID"
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/traffic-native-hello.sql "$E29_WORK/world-native-traffic.log" --role target &
  E29_TRAFFIC_PID=$!
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/native-deploy.sql "$E29_WORK/hello-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/hello/e29-hello-bug69-2.0.1.zip
  wait "$E29_TRAFFIC_PID"
)
```

### Shared mixed-version checkpoint

After Hello deploys, verify Hello 2.0.0 and World 1.1.0 together, then invoke/read both actual consumers. Hello must record the template path and World the legacy path, with the same configured greeting.

```sql
set serveroutput on
select component,version,maintenance,systimestamp observed_at from e29_consumers order by component;
declare n number; begin
 select count(*) into n from e29_consumers where maintenance=0 and ((component='Hello' and version='2.0.0') or(component='World' and version='1.1.0'));
 if n<>2 then raise_application_error(-20240,'mixed installed versions missing'); end if;
 hello_consumer('mixed-hello');world_consumer('mixed-world');commit;
 if e29_bridge.read_message('mixed-hello')<>'Hello World' or e29_bridge.read_message('mixed-world')<>'Hello World' then raise_application_error(-20241,'mixed readback'); end if;
 select count(*) into n from e29_requests where (request_id='mixed-hello' and contract='template') or(request_id='mixed-world' and contract='legacy');
 if n<>2 then raise_application_error(-20242,'mixed API paths not observed'); end if;
 dbms_output.put_line('E29_MIXED_2_AND_1_1_READ_WRITE_PASS');
end;
/
```

Run the mixed-version check before opening the World window:

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/mixed-version.sql "$E29_WORK/mixed-version.log" --role target
```

[Functional test record](sprint_E.29_tests.md) owns the actual results and overlap evidence. Update the gallery with real readable captures when window access returns.

### Verify real structured parameters after Hello moves

This probe uses the newly migrated Hello contract with distinct active entry IDs. It must persist **Hola Mundo** and the actual JSON entry parameters, while an unknown template must reject without inserting a greeting. World remains on its legacy implementation until chapter 7. A mere version-label switch cannot satisfy these assertions.

```sql
set serveroutput on
declare hi number; wi number; n number; before_count number; begin
 select entry_id into hi from hello_entries where entry_text='Hola';
 select entry_id into wi from world_entries where entry_text='Mundo';
 select count(*) into before_count from greeting_history;
 begin
  e29_bridge.template_write('Hello','invalid-template-proof','unknown',sys.odcivarchar2list(to_char(hi),to_char(wi)));
  raise_application_error(-20286,'unknown template accepted');
 exception when others then if sqlcode<>-20271 then raise; end if; end;
 select count(*) into n from greeting_history;
 if n<>before_count then raise_application_error(-20287,'rejected template wrote history'); end if;
 e29_bridge.template_write('Hello','typed-parameter-proof','configured-greeting',sys.odcivarchar2list(to_char(hi),to_char(wi)));commit;
 if e29_bridge.read_message('typed-parameter-proof')<>'Hola Mundo' then raise_application_error(-20288,'structured inputs ignored'); end if;
 select count(*) into n from e29_requests r join e29_greeting_details d on r.greeting_id=d.greeting_id
 where r.request_id='typed-parameter-proof' and r.contract='template' and d.template_name='configured-greeting'
 and to_number(json_value(d.parameters_json,'$[0]'))=hi and to_number(json_value(d.parameters_json,'$[1]'))=wi;
 if n<>1 then raise_application_error(-20289,'structured representation missing'); end if;
 dbms_output.put_line('ACTUAL_STRUCTURED_PARAMETERS_RENDER_HOLA_MUNDO_PASS');
end;
/
```

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29" progress/E.29/tests/qualified-typed-params.sql "$E29_WORK/structured-parameters.log" --role target
```

## 7. Migrate World while Hello remains active

The partner's independently produced **training-bug69-world** supplies **e29-world-bug69-2.0.3.zip**, with its own immutable [original artifact receipt](tests/world-artifact.json). It shares the accepted baseline history, so native changesets do not recreate or overwrite existing data. World changes to the template API while Hello's earlier installed release remains in place. Record both input repositories and hashes; identical version strings do not mean identical archives.

### Explain the second window and recovery

The following SQL repeats the same bounded scenario for World. The unaffected Hello consumer now uses its installed template implementation throughout its write/readback traffic. Recovery must preserve the already completed Hello 2.0.0 state as well as roll back World's partial route/journal transaction.

```sql
set serveroutput on
begin
 update e29_consumers set maintenance=1 where component='World' and version='1.1.0' and maintenance=0;
 if sql%rowcount<>1 then raise_application_error(-20229,'unexpected starting component state'); end if;
 commit;
end;
/
select component,version,maintenance,systimestamp observed_at from e29_consumers order by component;
begin begin world_consumer('must-be-rejected-world'); raise_application_error(-20230,'maintenance bypass'); exception when others then if sqlcode<>-20201 then raise; end if; dbms_output.put_line('MIGRATING_World_REJECTED_AS_EXPECTED'); end; end;
/
```

```sql
set serveroutput on
begin
 for i in 1..100 loop
  hello_consumer('during-world-'||to_char(i));
  if e29_bridge.read_message('during-world-'||to_char(i))<>'Hello World' then raise_application_error(-20233,'unaffected readback'); end if;
  commit;
  dbms_output.put_line('UNAFFECTED:Hello:'||i||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  dbms_session.sleep(.5);
 end loop;
end;
/
```

```sql
update e29_consumers set version='2.0.0' where component='World';
insert into e29_migrations values('World','partial');
prompt E29_EXPECTED_WORLD_INTERRUPTION
exit failure rollback
```

```sql
set serveroutput on
declare n number; begin
 select count(*) into n from e29_consumers where component='World' and version='1.1.0' and maintenance=1;
 if n<>1 then raise_application_error(-20231,'interrupted route escaped rollback'); end if;
 select count(*) into n from e29_migrations where component='World';
 if n<>0 then raise_application_error(-20232,'partial journal escaped rollback'); end if;
 dbms_output.put_line('E29_WORLD_INTERRUPTION_ROLLBACK_PASS');
end;
/
```

The second native-application observation stream uses the same measurement with distinct request IDs:

```sql
set serveroutput on
begin
 for i in 1..40 loop
  declare m number; v varchar2(20); begin
   select maintenance,version into m,v from e29_consumers where component='World';
   hello_consumer('native-world-'||i);
   if e29_bridge.read_message('native-world-'||i)<>'Hello World' then raise_application_error(-20234,'native-deploy overlap readback'); end if;
   commit;
   dbms_output.put_line('NATIVE_OVERLAP:Hello:'||i||':'||m||':'||v||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  end;
  dbms_session.sleep(.5);
 end loop;
end;
/
```

The complete native World cutover is:

```sql
declare n number; begin
 select count(*) into n from e29_consumers where component='World' and maintenance=1 and version='1.1.0';
 if n<>1 then raise_application_error(-20220,'World window not prepared'); end if;
 update e29_consumers set version='2.0.0',maintenance=0 where component='World';
 update lab_components set version='2.0.0' where component='World';
 insert into e29_migrations values('World','2.0.0');
end;
/
commit;
```

### Execute the second native window

Select/download the independently produced World input, then run its displayed SQL in the same order. Keep the traffic in its own connection. Verify the repository, archive name and SOURCE_SHA before invoking PROJECT.

::: {.cli}

```bash
git -C "$E29_WORK/APEX_CICD_E.29_Foundation_2x" switch --detach training-bug69-world
```

:::

::: {.vscode}

Choose **File: Open Folder** from the Command Palette to return to the partner checkout.

![Open a different local checkout.](screenshots/steps/folder-command.png){style="--preview-width: 55.74%"}

Select **APEX_CICD_E.29_Foundation_2x** under the exercise folder.

![Select the partner checkout.](screenshots/steps/world-folder.png){style="--preview-width: 55.74%"}

To inspect the original World release shown here, click the branch or tag in the partner status bar and choose **v2.0.0**. The Bash replay below downloads `training-bug69-world`.

![The world release tag in its own repository.](screenshots/steps/world-tag.png){style="--preview-width: 55.74%"}

Use Quick Open (⌘P or Ctrl+P) and select **procedures/world_consumer.sql**.

![Open the tagged world source.](screenshots/steps/world-picker.png){style="--preview-width: 55.74%"}

![The world SQL from the selected release.](screenshots/steps/world-source.png)

:::

In either mode, run the shared Bash commands from the progress checkout. Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29_Foundation_2x"
out="$repo/artifact/world"
mkdir -p "$out"
git -C "$repo" fetch origin tag training-bug69-world
gh release download training-bug69-world --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$out"
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-world^{commit}')"
(cd "$out" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.29/verify_artifact.py "$repo" training-bug69-world "$out/e29-world-bug69-2.0.3.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -eu
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/world-window-start.sql "$E29_WORK/world-start.log" --role target
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/traffic-during-world.sql "$E29_WORK/hello-traffic.log" --role target &
  E29_TRAFFIC_PID=$!
  if python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/world-interrupt.sql "$E29_WORK/world-interruption.log" --role target; then
    printf 'Unexpected successful interruption command\n'
    exit 1
  else
    grep -Fx E29_EXPECTED_WORLD_INTERRUPTION "$E29_WORK/world-interruption.log"
  fi
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/world-recovery.sql "$E29_WORK/world-recovery.log" --role target
  wait "$E29_TRAFFIC_PID"
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/traffic-native-world.sql "$E29_WORK/hello-native-traffic.log" --role target &
  E29_TRAFFIC_PID=$!
  python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/world-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/world/e29-world-bug69-2.0.3.zip
  wait "$E29_TRAFFIC_PID"
)
```

**Checkpoint:** both consumers must end at 2.0.0 with maintenance off. The final state is the union of the two independently installed native inputs, not evidence that one old repository tree describes every subsequently installed component.

## 8. Verify preservation, exact requests and handoff

### Explain the final assertions

This complete SQL checks both installed consumer versions, every retained original history row, both configurations in both directions, request-to-history text/identity and all 100 unaffected requests per window. It exercises both upgraded consumers and rejects a duplicate request without adding history. These checks cover successful consumer requests up to this execution boundary. A later browser greeting has its own before/after count and new ID evidence; it must not be retroactively treated as one of the consumer workload IDs.

```sql
set serveroutput on
select component,version,maintenance from e29_consumers order by component;
select component,installed,version from lab_components order by component;
select component,version from e29_migrations order by component;
declare n number; before_count number; after_count number; begin
 select count(*) into n from lab_components where component='Foundation' and version='2.0.0';
 if n<>1 then raise_application_error(-20290,'Foundation version lost'); end if;
 select count(*) into n from greeting_history h full outer join e29_greeting_details d on d.greeting_id=h.greeting_id where h.greeting_id is null or d.greeting_id is null or h.greeting_text<>d.greeting_text;
 if n<>0 then raise_application_error(-20291,'dual representation mismatch'); end if;
 select count(*) into n from e29_consumers where version='2.0.0' and maintenance=0;
 if n<>2 then raise_application_error(-20250,'final consumer versions'); end if;
 select count(*) into n from (select * from e29_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20251,'original history changed'); end if;
 select count(*) into n from ((select * from e29_preserved_hello_config minus select * from hello_config) union all(select * from hello_config minus select * from e29_preserved_hello_config));
 if n<>0 then raise_application_error(-20252,'Hello configuration changed'); end if;
 select count(*) into n from ((select * from e29_preserved_world_config minus select * from world_config) union all(select * from world_config minus select * from e29_preserved_world_config));
 if n<>0 then raise_application_error(-20253,'World configuration changed'); end if;
 select count(*) into n from e29_requests r left join greeting_history h on h.greeting_id=r.greeting_id where h.greeting_id is null or h.greeting_text<>r.greeting_text or (r.request_id='typed-parameter-proof' and h.greeting_text<>'Hola Mundo') or (r.request_id='legacy-text-proof' and h.greeting_text<>'Legacy E29 arbitrary text') or (r.request_id not in ('typed-parameter-proof','legacy-text-proof') and h.greeting_text<>'Hello World');
 if n<>0 then raise_application_error(-20254,'successful request readback mismatch'); end if;
 select count(*) into n from (select greeting_id from e29_requests group by greeting_id having count(*)<>1);
 if n<>0 then raise_application_error(-20255,'multiple requests share a greeting'); end if;
 select count(*) into n from greeting_history h where not exists(select 1 from e29_preserved_history p where p.greeting_id=h.greeting_id) and not exists(select 1 from e29_requests r where r.greeting_id=h.greeting_id);
 if n<>0 then raise_application_error(-20256,'unattributed new greeting'); end if;
 select count(*) into n from e29_requests where request_id like 'during-hello-%';
 if n<>100 then raise_application_error(-20257,'World traffic lost'); end if;
 select count(*) into n from e29_requests where request_id like 'during-world-%';
 if n<>100 then raise_application_error(-20258,'Hello traffic lost'); end if;
 hello_consumer('final-hello');world_consumer('final-world');commit;
 select count(*) into before_count from greeting_history;
 begin hello_consumer('final-hello');raise_application_error(-20259,'duplicate accepted'); exception when others then if sqlcode<>-20202 then raise; end if; end;
 select count(*) into after_count from greeting_history;
 if before_count<>after_count then raise_application_error(-20260,'duplicate changed history'); end if;
 if e29_bridge.read_message('final-hello')<>'Hello World' or e29_bridge.read_message('final-world')<>'Hello World' then raise_application_error(-20261,'final readback'); end if;
 dbms_output.put_line('E29_EXACTLY_ONCE_PRESERVED_HISTORY_CONFIGURATION_PASS');
end;
/
select count(*) history_rows from greeting_history;
select count(*) successful_request_ids from e29_requests;
```

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/APEX_CICD_E.29_Foundation_2x" progress/E.29/tests/qualified-final-preservation.sql "$E29_WORK/final-preservation.log" --role target
```

Require E29_EXACTLY_ONCE_PRESERVED_HISTORY_CONFIGURATION_PASS. Stop and diagnose any missing marker or mismatch before claiming the migration succeeded.

The [test record](sprint_E.29_tests.md), [requirement checklist](sprint_E.29_requirements_evidence.md), [handover](sprint_E.29_handover.md) and [archive](chat/index.html) retain actual observations and gaps. Native/SQL evidence is supported by the later actual [authenticated browser execution](tests/browser-acceptance.md) and [graphical source replay](tests/vscode-graphical-replay.md). The gallery retains actual interactions, dated failures and recovery without substituting screenshots for functional checks.

After chapter 9, carry the receiving tag, artifact and independent component releases into the completed E.30 branch and promotion lesson.

## 9. Inspect the completed browser case {#resume-the-prepared-before-and-after-browser-case}

### Retained apps — read-only inspection

If an instructor retained the completed apps, app **829004 / E29_VISUAL** contains the submitted greeting. On a clean lab, skip to [Separate fresh-target browser replay](#separate-fresh-target-browser-replay). For the completed case, open [the retained app](http://127.0.0.1:8080/ords/f?p=829004:1) using the prepared lab login and choose **Greeting history** in the application menu. Refresh the report. Compare ID 21, **Hello E29 World review**, with original ID 1, **Hello World**. Keep the saved action count at one. The captures follow the order of the original execution.

![Original Home with Create greeting.](screenshots/original-home.png)

![Original Greeting history with ID 1.](screenshots/original-history.png)

![Home after receiving v1.2.0 with Save partner greeting.](screenshots/updated-home.png)

![The two selected entries before the recorded submission.](screenshots/greeting-inputs.png)

![Success after the single submission.](screenshots/greeting-submitted.png)

![Refreshed history showing ID 21 and original ID 1.](screenshots/greeting-history-refreshed.png)

On the separate migration app **829003**, inspect Installed components, Hello configuration, World configuration and Greeting history. The original four rows and both default entries are the comparison points.

![Installed Foundation, Hello and World at 2.0.0.](screenshots/qualified-components.png)

![Hello configuration.](screenshots/qualified-hello-config.png)

![World configuration.](screenshots/qualified-world-config.png)

![Original four rows on the migration target.](screenshots/qualified-original-history.png)

### Run the read-only assertions independently

For either chapter 9 route, open a new Bash session and acquire the evidence checkout and tagged receiver using the following block. The variables are local to this chapter. The verified release contains the SQLcl project metadata needed for both read-only checks. Run the [native toolchain setup](#prepare-the-native-toolchain-for-database-checks) in this shell after cloning. The operator supplies the existing private connection file. Role **visual_target** reads 829004 and role **target** reads 829003.

```bash
set -e
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-inspect.XXXXXX")
git clone --depth 1 --filter=blob:none --sparse --branch main \
  https://github.com/rstyczynski/APEX_CICD.git "$E29_WORK/progress"
cd "$E29_WORK/progress"
git sparse-checkout set --no-cone '/sprint-work/E.29/' '/progress/E.29/tests/' '/docs/training/scripts/'
E29_PROGRESS=$(git rev-parse --show-toplevel)
printf 'Exercise folder: %s\n' "$E29_WORK"
E29_UI_WORK=$E29_WORK
git clone --branch training-bug69-page --single-branch https://github.com/rstyczynski/APEX_CICD_E.29.git "$E29_UI_WORK/receiver"
```

Continue with these two assertions only for retained apps. The first assertion tests the exact submitted text, count of two rows, original greeting and both complete configuration snapshots.

```sql
-- Prepared assertion: run only after one actual browser submission and history refresh.
set serveroutput on
select greeting_id,greeting_text from greeting_history order by greeting_id;
declare n number;begin
 select count(*) into n from greeting_history where greeting_text='Hello E29 World review';
 if n<>1 then raise_application_error(-20392,'expected one exact browser greeting');end if;
 select count(*) into n from greeting_history;
 if n<>2 then raise_application_error(-20393,'visual browser history count mismatch');end if;
 select count(*) into n from (select * from e29_visual_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20394,'visual original history changed');end if;
 select count(*) into n from ((select * from e29_visual_preserved_hello_cfg minus select * from hello_config) union all(select * from hello_config minus select * from e29_visual_preserved_hello_cfg));
 if n<>0 then raise_application_error(-20395,'visual Hello configuration changed');end if;
 select count(*) into n from ((select * from e29_visual_preserved_world_cfg minus select * from world_config) union all(select * from world_config minus select * from e29_visual_preserved_world_cfg));
 if n<>0 then raise_application_error(-20396,'visual World configuration changed');end if;
 dbms_output.put_line('E29_VISUAL_SINGLE_BROWSER_GREETING_AND_PRESERVATION_PASS');
end;
/
```

```bash
python3 sprint-work/E.29/native.py "$E29_UI_WORK/receiver" progress/E.29/tests/visual-browser-readback.sql "$E29_UI_WORK/visual-readback.log" --role visual_target
```

Expect **E29_VISUAL_SINGLE_BROWSER_GREETING_AND_PRESERVATION_PASS**. The second assertion compares the installed configuration with its saved values on the migrated target.

```sql
set serveroutput on
select component,version from lab_components order by component;
select component,version,maintenance from e29_consumers order by component;
select * from hello_config;
select * from world_config;
declare n number;begin
 select count(*) into n from ((select * from e29_preserved_hello_config minus select * from hello_config) union all (select * from hello_config minus select * from e29_preserved_hello_config));
 if n<>0 then raise_application_error(-20401,'Hello configuration changed');end if;
 select count(*) into n from ((select * from e29_preserved_world_config minus select * from world_config) union all (select * from world_config minus select * from e29_preserved_world_config));
 if n<>0 then raise_application_error(-20402,'World configuration changed');end if;
 dbms_output.put_line('E29_FINAL_CONFIG_EQUALITY_READONLY_PASS');
end;
/
```

```bash
python3 sprint-work/E.29/native.py "$E29_UI_WORK/receiver" progress/E.29/tests/final-qualified-config-readonly.sql "$E29_UI_WORK/qualified-config.log" --role target
```

Expect **E29_FINAL_CONFIG_EQUALITY_READONLY_PASS**. This completes the retained workflow. [Observed browser result](tests/browser-acceptance.md) · [Migration results](tests/qualified-results.json)

### Separate fresh-target browser replay

Use the independent chapter 9 checkout from [above](#run-the-read-only-assertions-independently). Run the same [lab readiness check](#prepare-the-native-toolchain-for-database-checks) from the independent progress checkout before creating the browser target. The run creates an empty E29_VISUAL schema for app 829004, downloads the immutable 2.x legacy ZIP, then installs it with the visual mapping. The preparation helper uses the same workspace and safeguards as chapter 4. The tag, source commit, checksum and archive inventory checks bind the ZIP to the partner checkout before native PROJECT deploys it.

```bash
bash docs/training/scripts/setup-apex-lab.sh --check
mkdir -p "$E29_UI_WORK/private"
chmod 700 "$E29_UI_WORK/private"
export E29_TRANSIENT_INPUT="$E29_UI_WORK/private/visual-role.json"
python3 sprint-work/E.29/prepare_replay.py e29-browser
```

The native deployment SQL uses the 829004 mapping and the qualified legacy checkout here.

```sql
set define on
-- Positional parameters are supplied by the single SQLcl invocation.
define DEFAULTS_FILE = '&1'
project deploy -file &2
```

```bash
baseline="$E29_UI_WORK/baseline"
archive="$baseline/artifact/e29-baseline-bug69-1.1.4.zip"
git clone --branch training-bug69-legacy --single-branch https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git "$baseline"
mkdir -p "$baseline/artifact"
gh release download training-bug69-legacy --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$baseline/artifact"
test "$(cat "$baseline/artifact/SOURCE_SHA")" = "$(git -C "$baseline" rev-parse 'training-bug69-legacy^{commit}')"
(cd "$baseline/artifact" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.29/verify_artifact.py "$baseline" training-bug69-legacy "$archive" "$E29_UI_WORK/legacy-receipt.json"
python3 sprint-work/E.29/native.py "$baseline" progress/E.29/tests/native-deploy.sql "$E29_UI_WORK/baseline-deploy.log" --role visual_target --sql-argument "$E29_PROGRESS/progress/E.29/tests/visual-mapping.properties" --sql-argument "$archive"
```

Run the chapter 4 choice SQL on the new visual schema. It adds the two exercise inputs and preserves both saved defaults.

```sql
set serveroutput on
insert into hello_entries(entry_text) values('Hello E29');
insert into world_entries(entry_text) values('World review');
commit;
select entry_id,entry_text from hello_entries where entry_text='Hello E29';
select entry_id,entry_text from world_entries where entry_text='World review';
select count(*) existing_matching_greetings from greeting_history where greeting_text='Hello E29 World review';
```

```bash
python3 sprint-work/E.29/native.py "$baseline" progress/E.29/tests/prepare-browser-choices.sql "$E29_UI_WORK/visual-choices.log" --role visual_target
```

Check the original control, all three 1.1.0 contracts and a single seed row before updating the app.

```sql
set serveroutput on
select page_id,page_title from apex_application_pages where application_id=829004 and page_id=1;
select application_id,owner,alias,version from apex_applications where application_id=829004;
select label from apex_application_page_buttons where application_id=829004 and page_id=1 and button_name='CREATE_GREETING';
select component,version from lab_components order by component;
select component,version,maintenance from e29_consumers order by component;
select count(*) baseline_history_rows from greeting_history;
declare n number; begin
 select count(*) into n from apex_applications where application_id=829004 and owner='E29_VISUAL' and alias='E29-VISUAL';
 if n<>1 then raise_application_error(-20380,'visual app mapping mismatch');end if;
 select count(*) into n from apex_application_page_buttons where application_id=829004 and page_id=1 and button_name='CREATE_GREETING' and label='Create greeting';
 if n<>1 then raise_application_error(-20381,'visual baseline control mismatch');end if;
 select count(*) into n from lab_components where component in('Foundation','Hello','World') and installed=1 and version='1.1.0';
 if n<>3 then raise_application_error(-20382,'visual baseline contracts mismatch');end if;
 select count(*) into n from e29_consumers where version='1.1.0' and maintenance=0;
 if n<>2 then raise_application_error(-20383,'visual consumer baseline mismatch');end if;
 select count(*) into n from greeting_history;
 if n<>1 then raise_application_error(-20384,'visual baseline history count');end if;
 select count(*) into n from greeting_history where greeting_text='Hello World';
 if n<>1 then raise_application_error(-20385,'visual baseline text mismatch');end if;
 select count(*) into n from user_objects where object_name in('E29_GREETING_DETAILS','E29_FOUNDATION_V2');
 if n<>0 then raise_application_error(-20386,'visual baseline already expanded');end if;
 dbms_output.put_line('E29_VISUAL_BASELINE_READY_FOR_REAL_UI_CAPTURE');
 dbms_output.put_line('NO_BROWSER_CAPTURE_OR_SUBMISSION_ASSERTED');
end;
/
```

```bash
python3 sprint-work/E.29/native.py "$baseline" progress/E.29/tests/visual-baseline-observe.sql "$E29_UI_WORK/before.log" --role visual_target
```

Sign in to [app 829004](http://127.0.0.1:8080/ords/f?p=829004:1) as `LAB_USER` with the password you set in the shared prerequisites. Observe **Create greeting** on Home and the one **Hello World** row in Greeting history. Preserve the baseline once on the fresh target with the snapshot SQL below. It creates three comparison tables and fails if the tables already exist.

```sql
set serveroutput on
create table e29_visual_preserved_history as select * from greeting_history;
create table e29_visual_preserved_hello_cfg as select * from hello_config;
create table e29_visual_preserved_world_cfg as select * from world_config;
select count(*) visual_original_history_rows from e29_visual_preserved_history;
begin dbms_output.put_line('E29_VISUAL_PAGE_BASELINE_PRESERVED');end;
/
```

Verify the ZIP against the tag using the comparator described in chapter 4. Native PROJECT then applies that ZIP under the 829004 mapping. The independent metadata check requires the correct owner, title and updated button.

```sql
set define on
-- Positional parameters are supplied by the single SQLcl invocation.
define DEFAULTS_FILE = '&1'
project deploy -file &2
```

```sql
-- Prepared assertion: run only after the actual before-state capture and page deployment.
set serveroutput on
select application_id,owner,alias from apex_applications where application_id=829004;
select page_id,page_title from apex_application_pages where application_id=829004 and page_id=1;
select label from apex_application_page_buttons where application_id=829004 and page_id=1 and button_name='CREATE_GREETING';
declare n number;begin
 select count(*) into n from apex_applications where application_id=829004 and owner='E29_VISUAL';
 if n<>1 then raise_application_error(-20390,'visual after owner mismatch');end if;
 select count(*) into n from apex_application_page_buttons where application_id=829004 and page_id=1 and button_name='CREATE_GREETING' and label='Save partner greeting';
 if n<>1 then raise_application_error(-20391,'visual after control mismatch');end if;
 select count(*) into n from apex_application_pages where application_id=829004 and page_id=1 and page_title='Hello/World - partner update';
 if n<>1 then raise_application_error(-20397,'visual after title mismatch');end if;
 dbms_output.put_line('E29_VISUAL_AFTER_PAGE_NATIVE_METADATA_PASS');
end;
/
```

```bash
(
  set -eu
  repo="$E29_UI_WORK/receiver"
  test -f "$repo/.dbtools/project.config.json"
  mkdir -p "$repo/artifact"
  git -C "$repo" fetch origin tag training-bug69-page
  gh release download training-bug69-page --repo rstyczynski/APEX_CICD_E.29 --dir "$repo/artifact"
  test "$(cat "$repo/artifact/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-page^{commit}')"
  (cd "$repo/artifact" && shasum -a 256 -c SHA256SUMS)
  python3 sprint-work/E.29/verify_artifact.py "$repo" training-bug69-page "$repo/artifact/e29-page-bug69-1.2.1.zip" "$E29_UI_WORK/page-receipt.json"
  python3 sprint-work/E.29/native.py "$repo" progress/E.29/tests/visual-preserve-before.sql "$E29_UI_WORK/snapshot.log" --role visual_target
  python3 sprint-work/E.29/native.py "$repo" progress/E.29/tests/native-deploy.sql "$E29_UI_WORK/deploy.log" --role visual_target --sql-argument "$E29_PROGRESS/progress/E.29/tests/visual-mapping.properties" --sql-argument artifact/e29-page-bug69-1.2.1.zip
  python3 sprint-work/E.29/native.py "$repo" progress/E.29/tests/visual-page-after.sql "$E29_UI_WORK/after.log" --role visual_target
)
```

After the metadata check passes, refresh Home, select **Hello E29** and **World review**, and press **Save partner greeting** once. Refresh the Greeting history report and run the same readback used for the retained app. It checks the original and new greeting and compares both saved configurations. Compare the exact text and one new row. The sequence-generated ID on a fresh lab can differ from 21.

```sql
-- Prepared assertion: run only after one actual browser submission and history refresh.
set serveroutput on
select greeting_id,greeting_text from greeting_history order by greeting_id;
declare n number;begin
 select count(*) into n from greeting_history where greeting_text='Hello E29 World review';
 if n<>1 then raise_application_error(-20392,'expected one exact browser greeting');end if;
 select count(*) into n from greeting_history;
 if n<>2 then raise_application_error(-20393,'visual browser history count mismatch');end if;
 select count(*) into n from (select * from e29_visual_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20394,'visual original history changed');end if;
 select count(*) into n from ((select * from e29_visual_preserved_hello_cfg minus select * from hello_config) union all(select * from hello_config minus select * from e29_visual_preserved_hello_cfg));
 if n<>0 then raise_application_error(-20395,'visual Hello configuration changed');end if;
 select count(*) into n from ((select * from e29_visual_preserved_world_cfg minus select * from world_config) union all(select * from world_config minus select * from e29_visual_preserved_world_cfg));
 if n<>0 then raise_application_error(-20396,'visual World configuration changed');end if;
 dbms_output.put_line('E29_VISUAL_SINGLE_BROWSER_GREETING_AND_PRESERVATION_PASS');
end;
/
```

```bash
python3 sprint-work/E.29/native.py "$E29_UI_WORK/receiver" progress/E.29/tests/visual-browser-readback.sql "$E29_UI_WORK/visual-readback.log" --role visual_target
```

### Finish the exercise

::: {.vscode}

Save any notes you want to keep. In each exercise window open the Command Palette and choose **Workspaces: Close Workspace**. The shared terminal below can run in the original shell.

![Close the exercise folder in VS Code.](screenshots/steps/close-folder.png){style="--preview-width: 55.74%"}

:::

## Cleanup: remove this tutorial's training targets

Run this section in each shell used for a fresh replay, after finishing its checks. Close the app and save any nonsecret logs first. The helper uses local SYSDBA to remove the allowlisted app and schema and verify both are absent. It checks application ownership and workspace membership before it changes Oracle. The Bash block selects the profile by the private file generated in this exercise. An inspection-only run skips Oracle cleanup.

```sql
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set echo off verify off serveroutput on
alter session set container=FREEPDB1;
set serveroutput on
declare
  target_schema varchar2(30) := '&1';
  target_app number := &2;
  n number;
begin
  if not ((target_schema='E29_TARGET2' and target_app=829002)
       or (target_schema='E29_QUALIFIED' and target_app=829003)
       or (target_schema='E29_VISUAL' and target_app=829004)
       or (target_schema='E30_AUTHOR_REPLAY' and target_app=830003)
       or (target_schema='E30_PATCH' and target_app=830001)
       or (target_schema='E30_MIGRATION' and target_app=830002)) then
    raise_application_error(-20420,'Target is not an allowed tutorial app/schema pair');
  end if;
  select count(*) into n from apex_applications
   where (application_id=target_app and (owner<>target_schema or workspace<>'E1_DEV_C'))
      or (owner=target_schema and application_id<>target_app);
  if n<>0 then raise_application_error(-20421,'Unexpected application ownership; cleanup refused'); end if;
  select count(*) into n from apex_workspace_schemas
   where schema=target_schema and workspace_name<>'E1_DEV_C';
  if n<>0 then raise_application_error(-20422,'Schema belongs to another workspace'); end if;
  select count(*) into n from apex_applications where application_id=target_app;
  if n=1 then apex_instance_admin.remove_application(p_application_id=>target_app); end if;
  select count(*) into n from apex_workspace_schemas
   where schema=target_schema and workspace_name='E1_DEV_C';
  if n>0 then apex_instance_admin.remove_schema(p_workspace=>'E1_DEV_C',p_schema=>target_schema); end if;
  select count(*) into n from dba_users where username=target_schema;
  if n=1 then execute immediate 'drop user '||dbms_assert.simple_sql_name(target_schema)||' cascade'; end if;
  select count(*) into n from dba_users where username=target_schema;
  if n<>0 then raise_application_error(-20423,'Schema remains after cleanup'); end if;
  select count(*) into n from apex_applications where application_id=target_app;
  if n<>0 then raise_application_error(-20424,'Application remains after cleanup'); end if;
  dbms_output.put_line('TUTORIAL_TARGET_REMOVED '||target_schema||' '||target_app);
end;
/
exit success
```

```bash
(
  set -eu
  test "$(git -C "$E29_PROGRESS" remote get-url origin)" = https://github.com/rstyczynski/APEX_CICD.git
  cd "$E29_PROGRESS"
  case "$(basename "$E29_WORK")" in
    e29-lesson.??????) profile=e29-migration; role_file="$E29_WORK/private/replay-role.json" ;;
    e29-inspect.??????) profile=e29-browser; role_file="$E29_WORK/private/visual-role.json" ;;
    *) printf '%s\n' 'Refusing cleanup outside a generated E.29 exercise directory' >&2; exit 1 ;;
  esac
  if test -f "$role_file"; then
    python3 docs/training/scripts/cleanup_target.py "$profile"
    rm -f -- "$role_file"
  fi
)
```

Each selected profile prints **TUTORIAL_TARGET_REMOVED**. Then discard this exercise's application clones, retaining the progress checkout for E.30 and any replay logs. From the same exercise shell, confirm that you want to delete those clones.

```bash
(
  set -eu
  test "$(git -C "$E29_WORK/progress" remote get-url origin)" = https://github.com/rstyczynski/APEX_CICD.git
  case "$(basename "$E29_WORK")" in
    e29-lesson.??????) set -- "$E29_WORK/APEX_CICD_E.29" "$E29_WORK/APEX_CICD_E.29_Foundation_2x" ;;
    e29-inspect.??????) set -- "$E29_WORK/receiver" "$E29_WORK/baseline" ;;
    *) exit 1 ;;
  esac
  test ! -f "$E29_WORK/private/replay-role.json"
  test ! -f "$E29_WORK/private/visual-role.json"
  printf 'Remove the two application clones from %s? [y/N] ' "$E29_WORK"
  read -r answer
  if [ "$answer" = y ]; then rm -rf -- "$@"; fi
)
```

::: {.cli}

[Next lesson · E.30 Partner branches and releases (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=cli)

:::

::: {.vscode}

[Next lesson · E.30 Partner branches and releases (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=vscode)

:::

## Version history

### 1.0.0 · Updated 2026-12-09 11:55 UTC+01:00

1. Linked both modes to Foundation desktop and Podman prerequisites.
2. Added the shared lab readiness check before the migration and browser target writes.
