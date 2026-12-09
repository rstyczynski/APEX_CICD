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

Bring a Hello/World Home page update from the 2.x partner repository into the 1.x receiver. Review the change, deploy the receiver’s SQLcl PROJECT package, and confirm the new greeting in APEX. Then upgrade Foundation and move Hello and World to the new API in separate maintenance windows.

Use the mode switch to choose CLI or VS Code. For a fresh lab, start at chapter 1. If your instructor has already deployed the two training apps, use chapter 9 to inspect the results without changing the apps.

::: {.cli}

[Inspect the completed lab apps](sprint_E.29_user_manual.html?mode=cli#resume-the-prepared-before-and-after-browser-case)

:::

::: {.vscode}

[Inspect the completed lab apps](sprint_E.29_user_manual.html?mode=vscode#resume-the-prepared-before-and-after-browser-case)

:::

## From partner pull request to running app {#reviewed-release-path}

A **pull request (PR)** proposes merging changes from a **head branch** into a **base branch**. In the CLI exercise, you cherry-pick the 2.x Home page change into the 1.x receiver, publish two branches for your run, then open and review your own PR. The head holds your cherry-pick. The base starts at the receiver’s original training tag and receives the change when you merge. This follows the [E.28 receiving PR exercise](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/).

![E.29 receiving PR flow. Fetch training/e29/page from the 2.x partner, cherry-pick it onto the local receiving branch, and push it as the PR head. Publish the original receiver baseline as the PR base. Open, review, and merge the PR into that run’s base.](receiving-pr-workflow.png)

A **Git tag** names a specific commit. A **GitHub release** publishes downloadable assets for that tag, including the SQLcl PROJECT package. In chapter 4, verify the downloaded package against the tagged revision, deploy it through SQLcl, then use **Save partner greeting** and refresh Greeting history to confirm the exact text.

## 1. Prepare the exact application and toolchain

The receiver is [APEX_CICD_E.29](https://github.com/rstyczynski/APEX_CICD_E.29); the partner is [APEX_CICD_E.29_Foundation_2x](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x). Both are public synthetic training repositories. Progress stays in APEX_CICD. The E.28 handoff uses the merged [1.x receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1) and [2.x source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2). The new native source derives from the actual root app/schema, rather than relabeling E.28's plain SQL fixture as a deployed APEX app.

Native replay uses the local Oracle 23.26.3/APEX 24.2 host, Java 21 and qualified SQLcl **25.4.1.0, build 25.4.1.022.0618**. The selected Git state's `.dbtools/project.config.json` must agree with the executing release. Read the actual release/build before every native operation. A newer executable or manually edited version field does not qualify it. [Oracle PROJECT documentation](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/project.html) defines native export, stage, verify, release, packaging and deployment. Use slashless staging branches because this pinned client has an observed slash-path verification defect.

The [shared lab prerequisites](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup) create the `E1_DEV_C` APEX workspace and your `LAB_USER` sign-in account. The migration exercise creates a separate database schema called `E29_QUALIFIED` and deploys app `829003` to that workspace. After deployment, open [app 829003](http://127.0.0.1:8080/ords/f?p=829003:1) in your browser and sign in as `LAB_USER` with the password you chose during setup. The training release was built from the application in the original author's `E29_AUTHOR` schema.

### Check the tools before you start

On macOS, follow the [Foundation installation steps](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#macos-tools) for Git, GitHub CLI, Python, Podman, and the pinned Java and SQLcl builds. Complete the local lab setup before continuing.

In the Bash session you’ll use for the lesson, put the pinned Java and SQLcl on PATH. The first line uses the default setup checkout from the prerequisites. If you installed the lab in a different checkout, change that line to point to its `.local-apex/tools` directory.

```bash
export E29_PREPARED_TOOLS="$HOME/apex-cicd-training-progress/.local-apex/tools"
export JAVA_HOME="$E29_PREPARED_TOOLS/jdk-21.0.12.1+1/Contents/Home"
export PATH="$JAVA_HOME/bin:$E29_PREPARED_TOOLS/sqlcl-25.4.1.022.0618/sqlcl/bin:$PATH"
```

Run the check below. It checks your GitHub CLI sign-in and uses `java` and `sql` from PATH. You’ll see a numbered result for each tool. Resolve missing or incompatible items through the prerequisites before continuing.

::: {.vscode}

Open VS Code first. In **Extensions**, search for `@builtin git` and confirm **Git — Git SCM Integration** is enabled. If you plan to open VS Code from Bash, follow the prerequisites to enable and check the launcher.

:::

```bash
(
  [[ -n ${BASH_VERSION:-} ]] || { printf '%s\n' 'Open Bash and rerun this check.'; exit 1; }
  item=0
  failed=0
  report() {
    item=$((item + 1))
    printf '%2d. %-22s %s\n' "$item" "$1" "$2"
    [[ $2 == OK ]] || failed=1
  }
  check() {
    local name=$1 failure=$2
    shift 2
    if "$@" >/dev/null 2>&1; then
      report "$name" OK
    else
      report "$name" "$failure"
    fi
  }

  java_build() {
    local version
    version=$(java -version 2>&1) && [[ $version == *'21.0.12.1+1'* ]]
  }
  sqlcl_build() {
    local version
    version=$(sql -noupdates -version) &&
      [[ $version == *'Release 25.4.1.0 '* && $version == *'Build: 25.4.1.022.0618' ]]
  }

  if command -v java >/dev/null; then
    check 'Java 21.0.12.1+1' 'WRONG BUILD OR CANNOT RUN' java_build
  else
    report 'Java (java)' 'MISSING FROM PATH'
  fi
  if command -v sql >/dev/null; then
    check 'SQLcl 25.4.1.022.0618' 'WRONG BUILD OR CANNOT RUN' sqlcl_build
  else
    report 'SQLcl (sql)' 'MISSING FROM PATH'
  fi
  if [[ -n ${JAVA_HOME:-} ]]; then
    check 'JAVA_HOME' 'POINTS TO A DIFFERENT JAVA' \
      test "$JAVA_HOME/bin/java" -ef "$(command -v java)"
  fi

  git_switch() {
    local commands
    commands=$(git --list-cmds=main) &&
      [[ $'\n'"$commands"$'\n' == *$'\nswitch\n'* ]]
  }
  check 'Git (with git switch)' 'MISSING OR TOO OLD' git_switch
  check 'GitHub CLI' MISSING gh --version
  check 'GitHub sign-in' 'SIGN-IN REQUIRED' gh api --hostname github.com user --jq .login
  check 'Python 3.10 or later' 'MISSING OR TOO OLD' python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))'
  check 'Podman' MISSING podman --version
  for tool in curl openssl shasum; do
    check "$tool" MISSING command -v "$tool"
  done

  missing=
  for tool in bash mktemp dirname basename cat chmod grep mkdir rm touch; do
    command -v "$tool" >/dev/null || missing="$missing $tool"
  done
  if [[ -n $missing ]]; then
    report 'System utilities' "MISSING:$missing"
  else
    report 'System utilities' OK
  fi

  if [[ $failed != 0 ]]; then
    printf '\n%s\n' 'Before continuing, complete the listed items in Foundation prerequisites and rerun the check.'
    exit 1
  fi
  printf '%s\n' 'E29_TOOLCHAIN_READY'
)
```

Continue when you see `E29_TOOLCHAIN_READY`. Keep this Bash session open through chapter 8. If you switch to another terminal, run the check there too.

### Get the progress checkout

The progress repository supplies the SQL and validation helpers. The two Foundation repositories supply the application sources. The walkthrough tag pins the scripts to this edition. The sparse checkout retrieves the operating files without the archived chat. For the CLI pull request exercise, sign in with a GitHub account that has write access to the E.29 receiver. Choose a new exercise folder for each replay.

```bash
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-lesson.XXXXXX") &&
git clone --depth 1 --filter=blob:none --sparse \
  --branch training/e29/walkthrough-v1.2.18 \
  https://github.com/rstyczynski/APEX_CICD.git "$E29_WORK/progress" &&
cd "$E29_WORK/progress" &&
git sparse-checkout set --no-cone '/sprint-work/E.29/' '/progress/E.29/tests/' '/docs/training/scripts/' &&
E29_PROGRESS=$(git rev-parse --show-toplevel) &&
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

In that terminal, set PATH and rerun the [startup tool check](#check-the-tools-before-you-start). Then run the setup below. The printed path confirms that you’re in the progress checkout.

```bash
cd "$(git rev-parse --show-toplevel)" &&
test -f progress/E.29/tests/create-training-target.sql &&
E29_PROGRESS=$PWD &&
E29_WORK=$(dirname "$E29_PROGRESS") &&
printf '%s\n' "$E29_PROGRESS"
```

![The actual integrated Bash terminal shows the progress-root check and resulting checkout path.](screenshots/steps/e29-bash-ready.png)

:::

### Check the local lab

Run the read-only lab check in the Bash session you’ll use for deployment. It verifies that Oracle, ORDS, APEX, and the training workspace and user are ready. Continue when you see `APEX_TRAINING_LAB_READY`. If it fails, follow the [lab readiness instructions](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-check).

```bash
bash "$E29_PROGRESS/docs/training/scripts/setup-apex-lab.sh" --check
```

### Create the migration schema and save its SQLcl connection

**Run the command below once.** [create-training-target.sh](tests/create-training-target.sh) runs the adjacent [create-training-target.sql](tests/create-training-target.sql) through SQL*Plus in Podman. It checks that the schema and app ID are available, creates `E29_QUALIFIED` for app `829003`, and saves the private `e29_target` connection. Run it with `source` so this Bash session keeps the connection folder and [read-only checks](../../sprint-work/E.29/checks.sh) for deployment.

Each exercise folder has its own saved connection. After a reset, run schema setup for the new exercise. If you already saved `e29_target` for this exercise, continue to the receiver clone below. The SQL reference is optional.

<details>
<summary>View the schema creation SQL</summary>

```sql
set echo off verify off heading off feedback off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
alter session set container=FREEPDB1;

declare
  matches number;
begin
  if not (('&e29_schema' = 'E29_QUALIFIED' and &e29_app = 829003)
       or ('&e29_schema' = 'E29_VISUAL' and &e29_app = 829004)) then
    raise_application_error(-20404, 'Select an E.29 tutorial schema and app ID pair');
  end if;
  select count(*) into matches from dba_users where username = '&e29_schema';
  if matches <> 0 then raise_application_error(-20401, 'Training schema already exists'); end if;
  select count(*) into matches from apex_applications where application_id = &e29_app;
  if matches <> 0 then raise_application_error(-20402, 'Training application already exists'); end if;
  select count(*) into matches from apex_workspaces where workspace = 'E1_DEV_C';
  if matches <> 1 then raise_application_error(-20403, 'Expected training workspace unavailable'); end if;
end;
/
create user &e29_schema identified by "&e29_password" quota 200m on users;
grant create session, create table, create view, create sequence, create procedure,
      create trigger, create type, create synonym to &e29_schema;
grant execute on sys.dbms_lock to &e29_schema;
begin
  apex_instance_admin.add_schema(p_workspace => 'E1_DEV_C', p_schema => '&e29_schema');
end;
/
undefine e29_password
prompt FRESH_TRAINING_TARGET_PREPARED
exit success
```

</details>

```bash
source "$E29_PROGRESS/progress/E.29/tests/create-training-target.sh"
```

Continue when you see `Saved SQLcl connection e29_target for E29_QUALIFIED.` If provisioning stops, keep the setup log private and check whether the schema was created before retrying.

::: {.cli}

### Clone the 1.x receiver

```bash
git clone https://github.com/rstyczynski/APEX_CICD_E.29.git "$E29_WORK/APEX_CICD_E.29"
```

### Enter the receiver checkout

From the progress checkout, enter the receiver and use this shell for the CLI steps. The support checkout is available at `../progress`.

```bash
cd ../APEX_CICD_E.29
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

::: {.cli}

```bash
git config --local user.name 'Foundation training'
git config --local user.email 'foundation-training@example.invalid'
```

:::

::: {.vscode}

```bash
git -C "$E29_WORK/APEX_CICD_E.29" config --local user.name 'Foundation training'
git -C "$E29_WORK/APEX_CICD_E.29" config --local user.email 'foundation-training@example.invalid'
```

:::

**Checkpoint:** source capture and delivery use the selected state's qualified native client. Fetching a partner history changes no target application.

## 2. Select the actual Home-page change

On the 2.x sender, `training/e29/page` changes the Home title to **Hello/World - partner update** and the submit control from **Create greeting** to **Save partner greeting**. The classic source and readable YAML change together. The underlying Save greeting snapshot PL/SQL process still calls `lab_runtime.record_greeting` and writes the actual immutable Greeting history. Review that process, rather than assuming a button-label change proves persistence.

::: {.cli}

### Replay selection from the recorded receiving main

:::

::: {.vscode}

### Select and attribute the same source in Source Control Graph

:::

Start from the receiver’s original training baseline and create a local exercise branch for the Home page change.

::: {.cli}

Run these commands from the receiver checkout.

:::

::: {.vscode}

Run the terminal commands from either training window. Each command names the receiver clone so it works from the progress checkout too.

:::

#### 1. Add the partner remote

Give the receiver a short name for the 2.x partner repository.

::: {.cli}

```bash
git remote add partner \
  https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git
```

:::

::: {.vscode}

In the receiver window, select **Git: Add Remote** from the Command Palette.

![Add Remote in the receiver.](screenshots/steps/remote-command.png){style="--preview-width: 55.74%"}

Enter `https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git` as the remote URL.

![The 2.x sender URL entered as a remote.](screenshots/steps/remote-url.png){style="--preview-width: 55.74%"}

Name the remote **partner** and press Enter.

![The remote name partner.](screenshots/steps/remote-name.png){style="--preview-width: 55.74%"}

:::

::: {.vscode}

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" remote get-url partner
```

Expect the 2.x URL you just entered.

:::

#### 2. Fetch the latest partner history

Fetch brings the partner’s Git history into the receiver checkout so you can cherry-pick the partner’s change onto your receiving branch. Your current branch and working files stay where they are.

::: {.cli}

```bash
git fetch --no-tags partner main
```

:::

::: {.vscode}

Choose **Git: Fetch From All Remotes**. Git updates the receiver’s remote-tracking branches.

![The fetch command in VS Code.](screenshots/steps/fetch-command.png){style="--preview-width: 55.74%"}

:::

::: {.vscode}

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" --no-pager log -1 --oneline partner/main
```

This shows the newest commit you just fetched from the partner’s `main`.

:::

#### 3. Fetch the receiver’s starting tag

Fetch the tag for the point where the receiving work started. If the fetch fails, check that the receiver’s `origin` ends in `APEX_CICD_E.29.git` before retrying.

::: {.cli}

```bash
git fetch origin tag training/e29/page-base
```

:::

::: {.vscode}

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" fetch origin tag training/e29/page-base
```

:::

#### 4. Fetch the tag for the partner’s Home page change

Fetch `training/e29/page` into the receiver so the cherry-pick can select the exact Home page commit, even after the partner publishes newer changes.

::: {.cli}

```bash
git fetch partner tag training/e29/page
```

:::

::: {.vscode}

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" fetch partner tag training/e29/page
```

:::

#### 5. Create the receiving exercise branch

Start from the receiver’s `training/e29/page-base` tag.

::: {.cli}

```bash
git switch -c rehearse-page training/e29/page-base
```

:::

::: {.vscode}

Select **Source Control: Focus on Graph View**. Locate the receiving baseline row, **ci: verify receiving candidates with the qualified native PROJECT toolchain**.

![The built-in Source Control Graph command.](screenshots/steps/graph-command.png){style="--preview-width: 55.74%"}

Select the baseline row and open its context menu (Shift+F10 or right-click). Confirm that the row carries the `training/e29/page-base` tag. On that same row select **Create Branch…**.

![Commit-specific Graph menu with Copy Commit Hash and Create Branch.](screenshots/steps/baseline-actions.png){style="--preview-width: 25.09%"}

Name the branch **receive-partner-page** and press Enter.

![The new receiving branch name.](screenshots/steps/branch-name.png){style="--preview-width: 55.74%"}

Check the branch label on the baseline before picking.

![The receiving branch at the historical baseline.](screenshots/steps/receiving-branch.png)

:::

::: {.vscode}

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" branch --show-current
```

Expect `receive-partner-page`. Before continuing, confirm the branch points to the starting tag. A successful check prints nothing.

```bash
training_start=$(git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" rev-parse HEAD) &&
  recorded_start=$(git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" rev-parse 'training/e29/page-base^{commit}') &&
  test "$training_start" = "$recorded_start"
```

:::

::: {.vscode}

#### 6. Inspect the partner commit

Look for **feat: show the partner Home update and Save partner greeting control** and confirm the `training/e29/page` tag.

Use the Graph reference picker next to **Graph**, filter for **partner/main**, select it and confirm **OK**.

![The partner/main remote branch in the graph filter.](screenshots/steps/partner-filter.png){style="--preview-width: 55.74%"}

Find the tagged commit and select **Copy Commit Hash**. Keep the full ID for the attribution step.

![Source commit menu with Cherry Pick and Copy Commit Hash.](screenshots/steps/pick-menu.png){style="--preview-width: 25.09%"}

:::

#### [6.]{.cli}[7.]{.vscode} Cherry-pick the Home page change {#cherry-pick-the-home-page-change}

A successful cherry-pick applies the tagged change and immediately creates a new local commit on your receiving exercise branch. The new commit starts with the partner’s commit message. A **commit message** is the text stored with a commit. Its first line is the subject you see in the Git log. A body can explain the change or record where it came from.

Use a semantic subject in the form `type: description`. This project puts only the change type before the colon. The partner’s subject, `feat: show the partner Home update and Save partner greeting control`, already follows that rule. [Project Git rules](https://github.com/rstyczynski/RUPStrikesBack/blob/7294192089584bc4b6d8c5f411d58cb875f53aa6/rules/generic/GIT_RULES.md)

::: {.cli}

```bash
git cherry-pick -x training/e29/page
```

To edit the message before Git creates the commit, add `--edit` to that command before running it. Git opens your configured editor. Save the semantic subject and keep the source line added by `-x`. [Git cherry-pick documentation](https://git-scm.com/docs/git-cherry-pick#Documentation/git-cherry-pick.txt---edit)


##### 6a. Read the full commit message

Use the latest commit to read its subject, body, and the source line added by `-x`.

```bash
git --no-pager log -1 --format=%B
```

##### 6b. View recent commit history

See up to ten commits on this branch, with a short ID and subject for each. The cherry-pick is the first entry.

```bash
git --no-pager log -10 --oneline
```

##### 6c. Optionally edit the commit message

If the cherry-pick is still the latest commit on your local exercise branch, run this command to open its message in your editor. Keep the semantic subject format and the source line. Saving the message gives the commit a new ID.

```bash
git commit --amend --only
```

If you want to make changes of your own, open your PR in Chapter 3 first. Then stage your edits with `git add` and use `git commit` with a semantic subject to record them in a separate commit after the cherry-pick. Push the same PR head to include the new commit in your open PR.

:::

::: {.vscode}

Open the tagged commit’s context menu again and select **Cherry Pick**.

:::

::: {.vscode}

#### 8. Record where the change came from

The Graph already created the receiving commit. Select **Git: Commit Staged (Amend)** to edit its message and add the full partner commit ID.

![Amend the new local pick.](screenshots/steps/amend-command.png){style="--preview-width: 55.74%"}

Keep the existing semantic subject or edit its description. Add a blank line and append `(cherry picked from commit ID)`. Replace `ID` with the full source commit ID you copied from the row tagged `training/e29/page`. Choose **Commit** at the bottom of the editor.

![Commit message with the full source trailer.](screenshots/13-vscode-source-trailer.png){style="--preview-width: 41.67%"}

![Commit the edited message.](screenshots/steps/amend-button.png){style="--preview-width: 25.79%"}

Choose **Save** if VS Code asks to save COMMIT_EDITMSG.

![Save the amended message.](screenshots/steps/save-message.png){style="--preview-width: 41.67%"}

Read the full message of the new receiving commit.

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" --no-pager log -1 --format=%B
```

Check that the source line contains the exact partner commit ID.

```bash
source_commit=$(git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" rev-parse 'training/e29/page^{commit}') &&
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" log -1 --format=%B |
  grep -Fx "(cherry picked from commit ${source_commit})"
```

:::

#### [7.]{.cli}[9.]{.vscode} Review the received page {#review-the-received-page}

Expect two source files. Look for the changed Home title and **Save partner greeting** control, and check that the greeting process still calls `lab_runtime.record_greeting`.

::: {.cli}

```bash
git --no-pager diff training/e29/page-base HEAD -- src
```

:::

::: {.vscode}

In the Graph reference picker select **receive-partner-page** and confirm.

![Select the receiving rehearsal branch.](screenshots/steps/receiver-filter.png){style="--preview-width: 55.74%"}

Expand the commit carrying the receiving branch label. Inspect its two files.

![The receiving pick and changed files.](screenshots/steps/picked-files.png)

Select **p00001.yaml** to inspect the Home title and submit control against the parent.

![The actual receiving YAML comparison.](screenshots/steps/picked-diff.png){style="--preview-width: 61.30%"}

The [earlier replay](tests/vscode-graphical-replay.md) also records the readable full comparison.

![The title and control changes together.](screenshots/vscode-replay-page-diff.png)

:::

::: {.vscode}

#### 10. Verify the starting point {#verify-the-starting-point}

The parent of your cherry-picked commit should match the recorded receiving baseline.

```bash
training_start=$(git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" rev-parse HEAD^) &&
  recorded_start=$(git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" rev-parse 'training/e29/page-base^{commit}') &&
  test "$training_start" = "$recorded_start"
```

#### 11. Verify the received source {#verify-the-received-source}

Fetch the reference pick that was reviewed in the receiving pull request.

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" fetch origin tag training/e29/page-pick
```

Compare its source tree with your exercise branch. A successful comparison prints nothing.

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" --no-pager diff --exit-code training/e29/page-pick HEAD -- src
```

:::

::: {.cli}

Continue to Chapter 3 with your cherry-pick on `rehearse-page`.

:::

## 3. Open and review a receiving pull request {#review-the-current-candidate-and-native-refusalrecovery}

::: {.cli}

### 1. Push the PR base

The receiver’s shared `main` already contains the Home page change. Push the commit tagged `training/e29/page-base` as your PR base. The `refs/heads/` prefix tells Git to create a branch from the tag.

```bash
suffix=${E29_WORK##*.}

git push origin \
  "training/e29/page-base:refs/heads/main-e29-$suffix"
```

`${E29_WORK##*.}` takes the part of the exercise folder path after the last dot and stores it in `suffix`. For a folder named `e29-lesson.BTrc2N`, both practice branches end in `BTrc2N`.

### 2. Push your cherry-pick as the PR head

Publish the commit on your local `rehearse-page` branch to the head branch for this run.

```bash
git push origin \
  "rehearse-page:refs/heads/receive-e29-$suffix"
```

### 3. Create your receiving PR

GitHub prints the URL of the PR you just created. Use that URL for the remaining steps.

```bash
E29_PR_URL=$(gh pr create --repo rstyczynski/APEX_CICD_E.29 \
  --base "main-e29-$suffix" \
  --head "receive-e29-$suffix" \
  --title 'Receive the Hello/World Home page update' \
  --body 'Cherry-picks the tagged Home page change from the Foundation 2.x training partner.') &&
printf '%s\n' "$E29_PR_URL"
```

### 4. Review your PR in the GitHub web interface

E.28 used VS Code’s pull request view, terminal commands such as `gh pr diff`, and GitHub’s web tabs. In this E.29 CLI step, `--web` opens the PR you just created in your browser. You’ll review it in the same GitHub interface a teammate sees when they open your PR link.

```bash
gh pr view "${E29_PR_URL:?Create your PR first}" --web
```

GitHub opens your PR on the **Conversation** tab. Under the title, confirm the head branch starts with `receive-e29-` and the base branch starts with `main-e29-`. Your PR number and branch suffix will differ from the example.

![Conversation tab on E.29 practice PR #5, with the head and base branches under the title and the Files changed tab beside Checks.](screenshots/pr-web-conversation.png){style="--preview-width: 100%"}

Select **Files changed**, then choose `p00001.yaml` in the file list. In the diff, find the new Home page title and the **Save partner greeting** button label.

![Files changed on the same practice PR, with the file list and both APEX diffs visible.](screenshots/pr-web-files-changed.png){style="--preview-width: 100%"}

The current `receiving-native` workflow runs on PRs targeting the shared `main`. On your practice branch, use the diff for review. The [original PR #1](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1) shows how the native check ran on the shared branch.

### 5. Merge the reviewed practice PR

After reviewing the diff, merge your PR into the base for your run. GitHub advances your `main-e29-` branch.

```bash
gh pr merge "$E29_PR_URL" --repo rstyczynski/APEX_CICD_E.29 --merge
```

Chapter 4 uses the published training ZIPs to deploy the reviewed Home page change.

:::

::: {.vscode}

### Inspect review and enforcement in GitHub

Open [PR #1](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1) in your browser and check the target branch and merge status.

#### Review the changes submitted for merge

Open **Files changed** and inspect the Home page change and receiving corrections.

![Files changed shows the Home title and submit control.](screenshots/receiving-pr-page-diff.png)

#### Trace the source commit

Open **Commits** and find the selected source and receiving attribution.

![Commits shows the chosen source and the receiving attribution.](screenshots/receiving-pr-source-origin.png){style="--preview-width: 44.24%"}

#### Check the verification result

Open **Checks** and look for **receiving-native**.

![Checks shows the required receiving-native job.](screenshots/receiving-pr-checks.png)

![Actual merged receiving PR preserves the source and receiving pick identities.](screenshots/receiving-pr-overview.png)

#### Read the verification logs

Open the native log and check the tested candidate and SQLcl build. The [recorded browser review](tests/github-native-review.md) includes the earlier failure and the successful retry.

![Actual failed native run shows the missing active connection.](screenshots/receiving-native-connection-error.png)

![Actual corrected receiving-native job succeeds with zero native verification errors.](screenshots/receiving-native-success.png)

:::

::: {.vscode}

**Checkpoint:** run **47939735172** failed because native filter verification had no database connection. GitHub refused the merge on this same PR. The corrected connection and native mapping candidate passed **47939948631**, then review refreshed before merge. [Refused merge](tests/blocked-merge.log), [review](tests/page-review.md), [failed run](tests/hosted-47939735172.log) and [corrected run](tests/hosted-47939948631.log) preserve the observations. The mapping fix makes the modifiable native installer consume DEFAULTS_FILE, following [Oracle's target-mapping procedure](https://www.oracle.com/a/tech/docs/apex-lifecycle-management-v3.pdf). The source merged first; [PR #2](https://github.com/rstyczynski/APEX_CICD_E.29/pull/2) then froze native release metadata on main.

:::

## 4. Deploy the reviewed page and verify its greeting

In chapters 2 and 3, you cherry-picked the Home page source change and reviewed it in a PR. Chapter 1 gave you the schema and connection. Here you use SQLcl PROJECT to install and confirm the original app, then deploy the reviewed Home page update.

In a fresh lab, install the [1.1.4 baseline package](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-legacy) to start with the original Home page. Then install the [1.2.1 Home page update](https://github.com/rstyczynski/APEX_CICD_E.29/releases/tag/training-bug69-page). Hello and World both use contract 1.1.0 during this exercise.

::: {.cli}

### Acquire the partner checkout for the baseline release

Clone the partner to get a separate working checkout of its release files and SQLcl project configuration. A release build uses those files to create a deployment ZIP. Here you use the baseline checkout to verify and deploy the published ZIP. This command clones the partner and selects the baseline tag in one step.

```bash
git clone --branch training-bug69-legacy \
  https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git \
  "$E29_WORK/APEX_CICD_E.29_Foundation_2x"
```

:::

::: {.vscode}

### Clone the partner for the baseline

Use **Git: Clone** to get a separate checkout of the partner’s release files and SQLcl project configuration. Those files are the inputs for a release build. Here you use the checkout to verify and deploy the published baseline ZIP.

![Clone the release repository at its first use.](screenshots/steps/partner-clone-command.png){style="--preview-width: 55.74%"}

Enter `https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git`.

![Partner repository to clone for the baseline release.](screenshots/steps/partner-clone-url.png){style="--preview-width: 55.74%"}

Select the same exercise parent so both release checkouts sit beside progress.

![Destination for the partner release checkout.](screenshots/steps/partner-destination.png){style="--preview-width: 55.74%"}

Open the cloned folder. Confirm **APEX_CICD_E.29_Foundation_2x** in Explorer.

![Explorer shows the partner release checkout.](screenshots/steps/partner-open.png){style="--preview-width: 27.78%"}

:::

::: {.vscode}

Click the branch name in its status bar and choose **v1.1.3** to locate the original partner baseline.

![Original partner baseline release v1.1.3.](screenshots/steps/baseline-tag.png){style="--preview-width: 55.74%"}

:::

### Download and verify the baseline ZIP

Use the partner’s baseline tag to verify the package before installing it. Start with an empty artifact directory.

#### Download the partner baseline ZIP

The partner clone already has `training-bug69-legacy`. Download the 1.1.4 ZIP and its verification files from that release into the partner’s `artifact` directory. This is the first package you’ll install.

```bash
repo="$E29_WORK/APEX_CICD_E.29_Foundation_2x"
out="$repo/artifact"
mkdir -p "$out" &&
  gh release download training-bug69-legacy \
    --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$out"
```

#### Verify the partner baseline ZIP

Check that `SOURCE_SHA` matches the tag and that the downloaded files match `SHA256SUMS`. The comparison script then checks the ZIP’s file list and contents against the tag’s `dist` directory. Continue only after all three checks pass.

```bash
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-legacy^{commit}')" &&
(cd "$out" && shasum -a 256 -c SHA256SUMS) &&
python3 "$E29_PROGRESS/sprint-work/E.29/verify_artifact.py" "$repo" training-bug69-legacy "$out/e29-baseline-bug69-1.1.4.zip" "$out/verified.json"
```

::: {.vscode}

### Select the verified partner baseline

Check out the partner’s baseline tag so the first installation uses the baseline’s own project configuration and SQLcl version.

```bash
git -C "$E29_WORK/APEX_CICD_E.29_Foundation_2x" switch --detach training-bug69-legacy
```

:::

### Deploy the baseline only on the prepared replay target

Use the fresh lab and the `e29_target` connection from [Chapter 1 setup](#create-the-migration-schema-and-save-its-sqlcl-connection). The mapping tells the package to install into the training workspace and use app ID `829003`. Keep the absolute path so the installer can find the mapping while it unpacks the ZIP.

```bash
E29_MAPPING="$E29_PROGRESS/progress/E.29/tests/qualified-mapping.properties"
```

Run this once on the empty schema from Chapter 1 to install the 1.1.4 ZIP. If SQLcl reports `Unknown connection e29_target`, finish [schema and connection setup](#create-the-migration-schema-and-save-its-sqlcl-connection) in this Bash session, then retry the deploy. If your app already shows **Create greeting**, go to [Confirm the baseline](#confirm-the-baseline). If it shows **Save partner greeting**, pick up at [Prepare distinct browser input](#prepare-distinct-browser-input-without-changing-defaults).

```bash
(
  cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" &&
  e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/e29-baseline-bug69-1.1.4.zip
exit
SQL
)
```

**Expected on a fresh install**

```text
UPDATE SUMMARY
Run:                         36
Previously run:               0
Filtered out:                 0
Total change sets:           36

Liquibase: Update has been successful. Rows affected: 0
Operation completed successfully.
```

**Expected if you run the same baseline ZIP again**

```text
Database is up to date, no changesets to execute

UPDATE SUMMARY
Run:                          0
Previously run:              36
Filtered out:                 0
Total change sets:           36

Operation completed successfully.
```

On a rerun, `Run: 0` means all 36 changesets in this ZIP were already applied. Continue to the baseline check.

### Confirm the baseline

Open [app 829003](http://127.0.0.1:8080/ords/f?p=829003:1) and sign in as `LAB_USER`. If you are using the already prepared lab with `~/projects/APEX_CICD/.local-apex/e1-secrets.json`, run this in a private terminal to display the saved `LAB_USER` password.

```bash
cat "$HOME/projects/APEX_CICD/.local-apex/e1-secrets.json" |
  python3 -c 'import json, sys; print(json.load(sys.stdin)["LAB_USER"])'
```

If you provisioned a new lab, use the password you entered during [Foundation lab setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup). If a lab operator supplied your lab, use the password they gave you.

Confirm that the Home page title is **APEX Delivery Laboratory** and the button reads **Create greeting** before preparing the update.

### Download and verify the Home page update

Use the receiver’s 1.2.1 release to update the baseline you just confirmed. If you already downloaded and verified this ZIP, go to [Deploy the Home page update](#deploy-the-home-page-update).

::: {.vscode}

#### Inspect the original receiver release in VS Code

Use the original sprint tag in the screenshots to find the receiver’s SQLcl project configuration. The commands below use the updated training tag to prepare the ZIP.

In the receiver status bar click the branch name. Type **v1.2.0** and select that release tag.

![Receiving page release v1.2.0.](screenshots/steps/receiver-tag.png){style="--preview-width: 55.74%"}

Open Quick Open (⌘P or Ctrl+P), enter **.dbtools/project.config.json**, and select the file to see the SQLcl version recorded by the receiver release.

![The selected project configuration file.](screenshots/steps/metadata-picker.png){style="--preview-width: 55.74%"}

![The tagged receiver project metadata.](screenshots/steps/receiver-metadata.png){style="--preview-width: 61.30%"}

:::

#### Fetch the receiving update tag

Fetch `training-bug69-page` so Git can identify the exact revision that produced the Home page update. Create an `artifact` directory in the receiver for the download.

```bash
repo="$E29_WORK/APEX_CICD_E.29" &&
out="$repo/artifact" &&
mkdir -p "$out" &&
git -C "$repo" fetch origin tag training-bug69-page
```

#### Download the receiving update ZIP

Download the 1.2.1 ZIP and its source commit and checksum files from the receiver’s GitHub release. The ZIP is the input to the update deployment.

```bash
gh release download training-bug69-page --repo rstyczynski/APEX_CICD_E.29 --dir "$out"
```

#### Verify the receiving update ZIP

Repeat the commit, checksum, and ZIP contents checks against the receiver’s update tag before installing it.

```bash
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-page^{commit}')" &&
(cd "$out" && shasum -a 256 -c SHA256SUMS) &&
python3 "$E29_PROGRESS/sprint-work/E.29/verify_artifact.py" "$repo" training-bug69-page "$out/e29-page-bug69-1.2.1.zip" "$out/verified.json"
```

### Select the verified receiving release

Check out the exact update release so SQLcl runs with its project configuration. `--detach` selects the tagged commit and leaves your practice branch at its current commit.

```bash
git -C "$E29_WORK/APEX_CICD_E.29" switch --detach training-bug69-page
```

### Deploy the Home page update

Deploy 1.2.1 to the same app. Continue after SQLcl reports `Liquibase: Update has been successful`. Reload the app and look for **Save partner greeting**.

```bash
(
  cd "$E29_WORK/APEX_CICD_E.29" &&
  e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/e29-page-bug69-1.2.1.zip
exit
SQL
)
```

### Prepare distinct browser input without changing defaults

Add optional choices so you can tell a newly submitted greeting apart from the baseline data. The SQL preserves the default choices. Run it once on your exercise target. If a choice already exists, inspect the prior run before retrying.

<details>
<summary>View the browser choices SQL</summary>

```sql
set serveroutput on
insert into hello_entries(entry_text) values('Hello E29');
insert into world_entries(entry_text) values('World review');
commit;
select entry_id,entry_text from hello_entries where entry_text='Hello E29';
select entry_id,entry_text from world_entries where entry_text='World review';
select count(*) existing_matching_greetings from greeting_history where greeting_text='Hello E29 World review';
```

</details>

```bash
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/browser-choices.log" 2>&1 <<SQL || { cat "$E29_WORK/browser-choices.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/prepare-browser-choices.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/browser-choices.log"
)
```

### Shared browser checkpoint — verified controlled replay

Use the browser checkpoint to see how a submission becomes a row in Greeting history. Chapter 9 shows the full baseline, deployment, submission, and refresh sequence on app 829004. Its original Home shows **Create greeting**. After receiving v1.2.0, the browser title is **Hello/World - partner update** and the actual control is **Save partner greeting**. Selecting **Hello E29** and **World review**, submitting once and reloading Greeting history produces exact **Hello E29 World review**, actual greeting ID21, exactly once beside original ID1. The breadcrumb H1 remains unchanged. [Actual browser/native record](tests/browser-acceptance.md) and [independent readback](tests/visual-browser-readback.log) preserve the result.

Qualified829003 remains the migration evidence target; it is not reset or given another browser greeting for this replay. Native before/after inventories support metadata/data checks but do not replace the actual browser observation. Both targets are already exercised: do not replay completed write-bearing steps merely to refresh evidence. Chapter9 provides the complete controlled sequence, actual captures and read-only recheck.

## 5. Preserve the baseline and upgrade the real Foundation

The [E.14 journey](../E.14/sprint_E.14_increment_demo.md) supplied the separate-window/recovery scenario. E.29 uses the actual app schema and independently produced native releases. The bridge's legacy and template paths call the actual lab_runtime persistence API, retain configuration and identify successful consumer requests. Per-consumer maintenance rejects the migrating consumer while the other can write and read back committed greetings. The finite workload below is an experiment, not an unlimited availability guarantee or production fencing qualification.

### Establish the actual 1.1 contract boundary

Start with the 1.1.4 baseline from chapter 4. Foundation, Hello and World use contract 1.1.0. The baseline uses the legacy API to save greetings from free-form text.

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
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/legacy-boundary.log" 2>&1 <<SQL || { cat "$E29_WORK/legacy-boundary.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-baseline-observe.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/legacy-boundary.log"
) && (
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/new-contract-absence.log" 2>&1 <<SQL || { cat "$E29_WORK/new-contract-absence.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-api-absence.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/new-contract-absence.log"
)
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
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/preserved-baseline.log" 2>&1 <<SQL || { cat "$E29_WORK/preserved-baseline.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/preserve-before-migration.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/preserved-baseline.log"
)
```

The actual capture retained four original rows and both default configurations: [execution record](tests/qualified-preserve-before.log). Source and target application IDs, installed contracts and native ZIP identities must agree with the selected experiment before continuing.

### Explain the native Foundation 2 expansion

Install the [2.0.2 Foundation package](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-foundation) to add the Foundation 2 schema and template API. Both consumers continue to use contract 1.1.0 until their own cutovers.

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

Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29_Foundation_2x" &&
out="$repo/artifact/foundation" &&
mkdir -p "$out" &&
git -C "$repo" fetch origin tag training-bug69-foundation &&
gh release download training-bug69-foundation --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$out" &&
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-foundation^{commit}')" &&
(cd "$out" && shasum -a 256 -c SHA256SUMS) &&
python3 "$E29_PROGRESS/sprint-work/E.29/verify_artifact.py" "$repo" training-bug69-foundation "$out/e29-foundation-bug69-2.0.2.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -u
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/foundation-legacy-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/foundation-legacy-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-foundation-traffic.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/foundation-legacy-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/foundation-deploy.log" 2>&1 <<SQL || { cat "$E29_WORK/foundation-deploy.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/foundation/e29-foundation-bug69-2.0.2.zip
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/foundation-deploy.log" &&
      grep -Fq 'Liquibase: Update has been successful' "$E29_WORK/foundation-deploy.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/foundation-observe.log" 2>&1 <<SQL || { cat "$E29_WORK/foundation-observe.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-foundation-observe.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/foundation-observe.log"
  ) || exit 1
)
```

**Checkpoint:** [actual qualification](tests/qualified-foundation-observe.log) shows Foundation 2.0.0, both consumers still 1.1.0, 84 matching greeting/representation rows and all 80 legacy requests. The native update summary describes only the selected artifact's changelog inventory. It is not a complete count of the compound target's already applied inputs. No direct SQL substitutes for PROJECT deployment, and no new technology or custom deployment control plane is used.

## 6. Migrate Hello while World remains active

Install the [2.0.1 Hello package](https://github.com/rstyczynski/APEX_CICD_E.29/releases/tag/training-bug69-hello) during the Hello maintenance window. It moves Hello to the template API while World continues using its legacy contract.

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

Download the native 1.x `training-bug69-hello` release into its own folder so its SOURCE_SHA/SHA256SUMS do not overwrite the page release's records. Inspect both before continuing. Chapter 4 shows how to pass the mapping and ZIP to `PROJECT DEPLOY`. Use a fresh baseline target, not the already completed target.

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

Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29" &&
out="$repo/artifact/hello" &&
mkdir -p "$out" &&
git -C "$repo" fetch origin tag training-bug69-hello &&
gh release download training-bug69-hello --repo rstyczynski/APEX_CICD_E.29 --dir "$out" &&
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-hello^{commit}')" &&
(cd "$out" && shasum -a 256 -c SHA256SUMS) &&
python3 "$E29_PROGRESS/sprint-work/E.29/verify_artifact.py" "$repo" training-bug69-hello "$out/e29-hello-bug69-2.0.1.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -u
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-start.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-start.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/hello-window-start.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-start.log"
  ) || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/world-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/traffic-during-hello.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  # Verify the interruption marker before recovery.
  if (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-interruption.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-interruption.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/hello-interrupt.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-interruption.log"
  ); then
    printf 'Unexpected successful interruption command\n'
    exit 1
  else
    grep -Fx E29_EXPECTED_HELLO_INTERRUPTION "$E29_WORK/hello-interruption.log" || exit 1
  fi
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-recovery.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-recovery.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/hello-recovery.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-recovery.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-native-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/world-native-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/traffic-native-hello.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-native-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-deploy.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-deploy.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/hello/e29-hello-bug69-2.0.1.zip
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-deploy.log" &&
      grep -Fq 'Liquibase: Update has been successful' "$E29_WORK/hello-deploy.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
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
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/mixed-version.log" 2>&1 <<SQL || { cat "$E29_WORK/mixed-version.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/mixed-version.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/mixed-version.log"
)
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
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/structured-parameters.log" 2>&1 <<SQL || { cat "$E29_WORK/structured-parameters.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-typed-params.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/structured-parameters.log"
)
```

## 7. Migrate World while Hello remains active

Install the partner’s [2.0.3 World package](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-world) during the World maintenance window. World moves to the template API while Hello stays active. The native changesets build on the installed baseline and preserve existing data.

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

Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29_Foundation_2x" &&
out="$repo/artifact/world" &&
mkdir -p "$out" &&
git -C "$repo" fetch origin tag training-bug69-world &&
gh release download training-bug69-world --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$out" &&
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-world^{commit}')" &&
(cd "$out" && shasum -a 256 -c SHA256SUMS) &&
python3 "$E29_PROGRESS/sprint-work/E.29/verify_artifact.py" "$repo" training-bug69-world "$out/e29-world-bug69-2.0.3.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -u
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-start.log" 2>&1 <<SQL || { cat "$E29_WORK/world-start.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/world-window-start.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-start.log"
  ) || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/traffic-during-world.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  if (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-interruption.log" 2>&1 <<SQL || { cat "$E29_WORK/world-interruption.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/world-interrupt.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-interruption.log"
  ); then
    printf 'Unexpected successful interruption command\n'
    exit 1
  else
    grep -Fx E29_EXPECTED_WORLD_INTERRUPTION "$E29_WORK/world-interruption.log" || exit 1
  fi
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-recovery.log" 2>&1 <<SQL || { cat "$E29_WORK/world-recovery.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/world-recovery.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-recovery.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-native-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-native-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/traffic-native-world.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-native-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-deploy.log" 2>&1 <<SQL || { cat "$E29_WORK/world-deploy.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/world/e29-world-bug69-2.0.3.zip
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-deploy.log" &&
      grep -Fq 'Liquibase: Update has been successful' "$E29_WORK/world-deploy.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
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
(
  cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/final-preservation.log" 2>&1 <<SQL || { cat "$E29_WORK/final-preservation.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-final-preservation.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/final-preservation.log"
)
```

Require E29_EXACTLY_ONCE_PRESERVED_HISTORY_CONFIGURATION_PASS. Stop and diagnose any missing marker or mismatch before claiming the migration succeeded.

The [test record](sprint_E.29_tests.md), [requirement checklist](sprint_E.29_requirements_evidence.md), [handover](sprint_E.29_handover.md) and [archive](chat/index.html) retain actual observations and gaps. Native/SQL evidence is supported by the later actual [authenticated browser execution](tests/browser-acceptance.md) and [graphical source replay](tests/vscode-graphical-replay.md). The gallery retains actual interactions, dated failures and recovery without substituting screenshots for functional checks.

After chapter 9, carry the receiving tag, artifact and independent component releases into the completed E.30 branch and promotion lesson.

## 9. Inspect the completed browser case {#resume-the-prepared-before-and-after-browser-case}

### Inspect apps your instructor has already deployed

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

For either chapter 9 route, open a new Bash session and acquire the evidence checkout and tagged receiver using the following block. The variables are local to this chapter. The verified release contains the SQLcl project metadata needed for both read-only checks. Run the [startup tool check](#check-the-tools-before-you-start) in this shell before cloning. The setup also creates a private SQLcl home and loads the same two read-only checks used in chapter 4.

```bash
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-inspect.XXXXXX") &&
git clone --depth 1 --filter=blob:none --sparse \
  --branch training/e29/walkthrough-v1.2.18 \
  https://github.com/rstyczynski/APEX_CICD.git "$E29_WORK/progress" &&
cd "$E29_WORK/progress" &&
git sparse-checkout set --no-cone '/sprint-work/E.29/' '/progress/E.29/tests/' '/docs/training/scripts/' &&
E29_PROGRESS=$(git rev-parse --show-toplevel) &&
printf 'Exercise folder: %s\n' "$E29_WORK" &&
E29_UI_WORK=$E29_WORK &&
git clone --branch training-bug69-page --single-branch https://github.com/rstyczynski/APEX_CICD_E.29.git "$E29_UI_WORK/receiver" &&
E29_SQL_HOME="$E29_WORK/private/sqlcl" &&
(umask 077 && mkdir -p "$E29_SQL_HOME") &&
source "$E29_PROGRESS/sprint-work/E.29/checks.sh"
```

For the retained apps, use the database passwords supplied by the lab operator. Start SQLcl with the private home below. At the SQLcl prompt, save each connection and enter its password when asked.

```bash
sql -nohistory -home "$E29_SQL_HOME" /nolog
```

```sql
connect -save e29_visual -savepwd E29_VISUAL@//127.0.0.1:1521/FREEPDB1
connect -save e29_target -savepwd E29_QUALIFIED@//127.0.0.1:1521/FREEPDB1
exit
```

For a fresh browser exercise, go to [Separate fresh-target browser replay](#separate-fresh-target-browser-replay). The exercise creates and saves its own connection.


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
(
  cd "$E29_UI_WORK/receiver" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_visual \
    > "$E29_UI_WORK/visual-readback.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/visual-readback.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/visual-browser-readback.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_UI_WORK/visual-readback.log"
)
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
(
  cd "$E29_UI_WORK/receiver" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_UI_WORK/qualified-config.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/qualified-config.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/final-qualified-config-readonly.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_UI_WORK/qualified-config.log"
)
```

Expect **E29_FINAL_CONFIG_EQUALITY_READONLY_PASS**. This completes the retained workflow. [Observed browser result](tests/browser-acceptance.md) · [Migration results](tests/qualified-results.json)

### Separate fresh-target browser replay

Use the independent chapter 9 checkout from [above](#run-the-read-only-assertions-independently). Run the same [lab readiness check](#check-the-local-lab) from the independent progress checkout before creating the browser target. The run creates an empty E29_VISUAL schema for app 829004, downloads the immutable 2.x legacy ZIP, then installs it with the visual mapping. The deployment uses the same workspace and safeguards as chapter 4. The tag, source commit, checksum and archive inventory checks bind the ZIP to the partner checkout before native PROJECT deploys it.

```bash
bash docs/training/scripts/setup-apex-lab.sh --check
```

Create the browser schema using the [target SQL from chapter 4](#create-the-migration-schema-and-save-its-sqlcl-connection). This command uses the selected page-release checkout for the toolchain check.

```bash
(
  set -o pipefail
  set +x
  cd "$E29_UI_WORK/receiver" || exit 1
  e29_check_project || exit 1
  E29_SCHEMA='E29_VISUAL'
  E29_APP='829004'
  nonce=$(openssl rand -hex 18) || exit 1
  E29_PASSWORD="Aa1_$nonce"
  test ! -e "$E29_WORK/private/$E29_SCHEMA.owned" || exit 1
  {
    printf 'set echo off verify off define on\n'
    printf 'define e29_schema = %s\n' "$E29_SCHEMA"
    printf 'define e29_app = %s\n' "$E29_APP"
    printf 'define e29_password = %s\n' "$E29_PASSWORD"
    cat "$E29_PROGRESS/progress/E.29/tests/create-training-target.sql"
  } | podman --connection apex-cicd exec -i --user oracle apex-db sqlplus -s / as sysdba \
      > "$E29_WORK/private/$E29_SCHEMA-setup.log" 2>&1 || {
    printf 'Oracle could not create the training schema. Inspect %s in your private directory.\n' "$E29_WORK/private/$E29_SCHEMA-setup.log" >&2
    exit 1
  }
  grep -Fx FRESH_TRAINING_TARGET_PREPARED "$E29_WORK/private/$E29_SCHEMA-setup.log" || exit 1
  touch "$E29_WORK/private/$E29_SCHEMA.owned" || exit 1
  sql -nohistory -home "$E29_SQL_HOME" -S -L /nolog <<SQL
set echo off verify off define off
whenever sqlerror exit failure rollback
connect -save e29_visual -savepwd $E29_SCHEMA/"$E29_PASSWORD"@//127.0.0.1:1521/FREEPDB1
exit success
SQL
)
```

The native deployment SQL uses the 829004 mapping and the qualified legacy checkout here.

```bash
baseline="$E29_UI_WORK/baseline" &&
archive="$baseline/artifact/e29-baseline-bug69-1.1.4.zip" &&
git clone --branch training-bug69-legacy --single-branch https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git "$baseline" &&
mkdir -p "$baseline/artifact" &&
gh release download training-bug69-legacy --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$baseline/artifact" &&
test "$(cat "$baseline/artifact/SOURCE_SHA")" = "$(git -C "$baseline" rev-parse 'training-bug69-legacy^{commit}')" &&
(cd "$baseline/artifact" && shasum -a 256 -c SHA256SUMS) &&
python3 sprint-work/E.29/verify_artifact.py "$baseline" training-bug69-legacy "$archive" "$E29_UI_WORK/legacy-receipt.json" && (
  cd "$baseline" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_visual \
    > "$E29_UI_WORK/baseline-deploy.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/baseline-deploy.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_PROGRESS/progress/E.29/tests/visual-mapping.properties"'
project deploy -file "$archive"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_UI_WORK/baseline-deploy.log" &&
    grep -Fq 'Liquibase: Update has been successful' "$E29_UI_WORK/baseline-deploy.log"
)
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
(
  cd "$baseline" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_visual \
    > "$E29_UI_WORK/visual-choices.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/visual-choices.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/prepare-browser-choices.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_UI_WORK/visual-choices.log"
)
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
(
  cd "$baseline" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_visual \
    > "$E29_UI_WORK/before.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/before.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/visual-baseline-observe.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_UI_WORK/before.log"
)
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
  set -u
  repo="$E29_UI_WORK/receiver"
  test -f "$repo/.dbtools/project.config.json" || exit 1
  mkdir -p "$repo/artifact" || exit 1
  git -C "$repo" fetch origin tag training-bug69-page || exit 1
  gh release download training-bug69-page --repo rstyczynski/APEX_CICD_E.29 --dir "$repo/artifact" || exit 1
  test "$(cat "$repo/artifact/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-page^{commit}')" || exit 1
  (cd "$repo/artifact" && shasum -a 256 -c SHA256SUMS)
  python3 sprint-work/E.29/verify_artifact.py "$repo" training-bug69-page "$repo/artifact/e29-page-bug69-1.2.1.zip" "$E29_UI_WORK/page-receipt.json" || exit 1
  (
    cd "$repo" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_visual \
      > "$E29_UI_WORK/snapshot.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/snapshot.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/visual-preserve-before.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_UI_WORK/snapshot.log"
  ) || exit 1
  (
    cd "$repo" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_visual \
      > "$E29_UI_WORK/deploy.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/deploy.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_PROGRESS/progress/E.29/tests/visual-mapping.properties"'
project deploy -file artifact/e29-page-bug69-1.2.1.zip
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_UI_WORK/deploy.log" &&
      grep -Fq 'Liquibase: Update has been successful' "$E29_UI_WORK/deploy.log"
  ) || exit 1
  (
    cd "$repo" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_visual \
      > "$E29_UI_WORK/after.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/after.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/visual-page-after.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_UI_WORK/after.log"
  ) || exit 1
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
(
  cd "$E29_UI_WORK/receiver" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_visual \
    > "$E29_UI_WORK/visual-readback.log" 2>&1 <<SQL || { cat "$E29_UI_WORK/visual-readback.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/visual-browser-readback.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_UI_WORK/visual-readback.log"
)
```

### Finish the exercise

::: {.vscode}

Save any notes you want to keep. In each exercise window open the Command Palette and choose **Workspaces: Close Workspace**. The shared terminal below can run in the original shell.

![Close the exercise folder in VS Code.](screenshots/steps/close-folder.png){style="--preview-width: 55.74%"}

:::

## Cleanup: remove this tutorial's training targets

Run this section in each shell used for a fresh replay, after finishing its checks. Close the app and save any nonsecret logs first. The SQL below checks app ownership and workspace membership before removing the exercise app and schema. Podman runs that SQL using the local database administrator. The Bash block selects the app and schema by the ownership marker created during this exercise. An inspection-only run skips Oracle cleanup.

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
  set -u
  test "$(git -C "$E29_PROGRESS" remote get-url origin)" = https://github.com/rstyczynski/APEX_CICD.git || exit 1
  cd "$E29_PROGRESS" || exit 1
  case "$(basename "$E29_WORK")" in
    e29-lesson.??????) schema=E29_QUALIFIED; app=829003 ;;
    e29-inspect.??????) schema=E29_VISUAL; app=829004 ;;
    *) printf '%s\n' 'Refusing cleanup outside a generated E.29 exercise directory' >&2; exit 1 ;;
  esac
  marker="$E29_WORK/private/$schema.owned"
  if test -f "$marker"; then
    set -o pipefail
    {
      printf 'set define on verify off\n'
      printf 'define 1 = %s\n' "$schema"
      printf 'define 2 = %s\n' "$app"
      cat docs/training/scripts/cleanup_target.sql
    } | podman --connection apex-cicd exec -i --user oracle apex-db sqlplus -s / as sysdba \
      > "$E29_WORK/private/cleanup.log" 2>&1 || exit 1
    grep -Fx "TUTORIAL_TARGET_REMOVED $schema $app" "$E29_WORK/private/cleanup.log" || exit 1
    rm -f -- "$marker" || exit 1
  fi
  if test -d "$E29_WORK/private/sqlcl"; then
    rm -rf -- "$E29_WORK/private/sqlcl"
  fi
)
```

Cleanup prints **TUTORIAL_TARGET_REMOVED**. Then discard this exercise's application clones, retaining the progress checkout for E.30 and any replay logs. From the same exercise shell, return to the progress checkout before deleting the application clones.

```bash
cd "$E29_PROGRESS" && (
  set -u
  test "$(git -C "$E29_WORK/progress" remote get-url origin)" = https://github.com/rstyczynski/APEX_CICD.git || exit 1
  case "$(basename "$E29_WORK")" in
    e29-lesson.??????) set -- "$E29_WORK/APEX_CICD_E.29" "$E29_WORK/APEX_CICD_E.29_Foundation_2x" ;;
    e29-inspect.??????) set -- "$E29_WORK/receiver" "$E29_WORK/baseline" ;;
    *) exit 1 ;;
  esac
  test ! -f "$E29_WORK/private/E29_QUALIFIED.owned" || exit 1
  test ! -f "$E29_WORK/private/E29_VISUAL.owned" || exit 1
  printf 'Remove the two application clones from %s? [y/N] ' "$E29_WORK"
  read -r answer || exit 1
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

### 1.2.18 · Updated 2026-12-09 21:57 UTC+01:00

1. Added a command to display the saved `LAB_USER` password on the prepared lab Mac.

### 1.2.17 · Updated 2026-12-09 21:51 UTC+01:00

1. Explained where to get the `LAB_USER` password at the baseline sign-in.

### 1.2.16 · Updated 2026-12-09 21:40 UTC+01:00

1. Pinned both setup routes to the source tag for this published walkthrough, including the scripts needed by a fresh clone.

### 1.2.15 · Updated 2026-12-09 21:36 UTC+01:00

1. Explained that a reset requires a new saved SQLcl connection and linked the missing-connection error back to setup.

### 1.2.14 · Updated 2026-12-09 21:27 UTC+01:00

1. Added expected SQLcl output for the initial 1.1.4 baseline deployment and a successful rerun.

### 1.2.13 · Updated 2026-12-09 21:24 UTC+01:00

1. Reduced baseline installation to the SQLcl version check and direct `PROJECT DEPLOY`, with resume instructions in the lesson text.

### 1.2.12 · Updated 2026-12-09 21:23 UTC+01:00

1. Put baseline download, installation, and confirmation before preparation of the Home page update in both modes.

### 1.2.11 · Updated 2026-12-09 21:19 UTC+01:00

1. Made the baseline step install only on an empty target and print the correct resume point for a previously installed app.

### 1.2.10 · Updated 2026-12-09 21:16 UTC+01:00

1. Explained how to resume Chapter 4 when the baseline or Home page update is already installed, and clarified the baseline refusal message.

### 1.2.9 · Updated 2026-12-09 21:02 UTC+01:00

1. Moved the lab check and schema initialization to Chapter 1 before cloning the application repositories.

### 1.2.8 · Updated 2026-12-09 20:58 UTC+01:00

1. Moved schema provisioning into a Bash file beside the SQL and replaced the inline block with one command.

### 1.2.7 · Updated 2026-12-09 20:54 UTC+01:00

1. Explained how to continue when the schema setup has already run, and replaced its silent refusal with a message.

### 1.2.6 · Updated 2026-12-09 20:15 UTC+01:00

1. Explained why the receiver fetches the partner change and why baseline deployment uses a separate clone.

### 1.2.5 · Updated 2026-12-09 20:11 UTC+01:00

1. Cloned the partner directly at the baseline tag in CLI mode and removed the redundant tag fetch.

### 1.2.4 · Updated 2026-12-09 20:04 UTC+01:00

1. Removed the standalone Bash setup block and created the private SQLcl folder during the schema setup.
2. Reused the same read-only SQLcl checks in the deployment and browser exercises.

### 1.2.3 · Updated 2026-12-09 18:38 UTC+01:00

1. Put `PROJECT DEPLOY` directly in all seven release steps and shortened the baseline and Home page deployment blocks.

### 1.2.2 · Updated 2026-12-09 18:33 UTC+01:00

1. Made the Bash provisioning action explicit, folded Chapter 4 SQL references, and showed the expected SQLcl connection confirmation.

### 1.2.1 · Updated 2026-12-09 18:31 UTC+01:00

1. Showed the macOS PATH setup before the startup tool check and added a lab check immediately after cloning the progress checkout.

### 1.2.0 · Updated 2026-12-09 18:22 UTC+01:00

1. Added one startup tool check for CLI and VS Code before cloning, with numbered PATH and version results and recovery through Foundation prerequisites.
2. Used SQLcl directly from PATH for native commands.

### 1.1.18 · Updated 2026-12-09 18:19 UTC+01:00

1. Showed how to export the pinned tool cache path in a new Bash session before running the lab check.

### 1.1.17 · Updated 2026-12-09 18:18 UTC+01:00

1. Used the saved progress checkout path for the Chapter 4 lab check so it works from either exercise checkout or their parent.

### 1.1.16 · Updated 2026-12-09 18:17 UTC+01:00

1. Explained the purpose of each Chapter 4 step from release selection to the browser checkpoint.

### 1.1.15 · Updated 2026-12-09 18:14 UTC+01:00

1. Explained why the exercise uses release ZIPs to deploy the Home page after the cherry-pick and PR.

### 1.1.14 · Updated 2026-12-09 18:12 UTC+01:00

1. Removed the optional pull after cloning the partner repository. The release steps fetch the tags they need.

### 1.1.13 · Updated 2026-12-09 18:09 UTC+01:00

1. Reduced the optional partner sync to one fast-forward pull.

### 1.1.12 · Updated 2026-12-09 16:57 UTC+01:00

1. Wrapped the CLI partner clone command to show its URL and destination on separate lines.

### 1.1.11 · Updated 2026-12-09 16:57 UTC+01:00

1. Simplified the CLI merge command to pass the PR URL directly.

### 1.1.10 · Updated 2026-12-09 16:56 UTC+01:00

1. Run the CLI cherry-pick and PR steps from the receiver checkout, use `suffix` for both branch names, and load support files from the progress checkout.

### 1.1.9 · Updated 2026-12-09 16:52 UTC+01:00

1. Named the shared branch suffix once and reused it in the CLI commands.

### 1.1.8 · Updated 2026-12-09 16:33 UTC+01:00

1. Explained how the exercise folder suffix is used to name both PR branches.

### 1.1.7 · Updated 2026-12-09 14:04 UTC+01:00

1. Showed the full Conversation and Files changed pages from the same practice PR.

### 1.1.6 · Updated 2026-12-09 14:02 UTC+01:00

1. Explained how to review the CLI exercise PR in GitHub’s web interface and added a Files changed screenshot.

### 1.1.5 · Updated 2026-12-09 13:58 UTC+01:00

1. Simplified the PR base push to use the lightweight baseline tag directly.

### 1.1.4 · Updated 2026-12-09 13:56 UTC+01:00

1. Put the PR branch names directly in the CLI commands.

### 1.1.3 · Updated 2026-12-09 13:55 UTC+01:00

1. Simplified the CLI PR pushes to use the receiver checkout path directly and report errors through Git.

### 1.1.2 · Updated 2026-12-09 13:51 UTC+01:00

1. Simplified the CLI PR setup by pushing the tagged commit directly as the trainee’s base branch.

### 1.1.1 · Updated 2026-12-09 13:43 UTC+01:00

1. Replaced the receiving PR diagram with a draw.io export that uses the same visual style as E.28.

### 1.1.0 · Updated 2026-12-09 13:36 UTC+01:00

1. Added an E.29 receiving PR diagram and a CLI exercise to publish, open, review, and merge the trainee’s own PR.

### 1.0.9 · Updated 2026-12-09 13:23 UTC+01:00

1. Streamlined the CLI transfer to the Git actions and the content review, removing the repeated branch, tag, and source comparisons.

### 1.0.8 · Updated 2026-12-09 13:21 UTC+01:00

1. Removed the redundant commit-attribution check from the CLI route and renumbered its remaining transfer steps.

### 1.0.7 · Updated 2026-12-09 13:17 UTC+01:00

1. Split full-message and recent-history inspection into separate CLI steps and explained how to amend the pick or add a follow-up commit.

### 1.0.6 · Updated 2026-12-09 12:59 UTC+01:00

1. Explained that cherry-pick creates a local commit and showed how to read or edit its semantic message while preserving source attribution.

### 1.0.5 · Updated 2026-12-09 12:55 UTC+01:00

1. Kept the terminal open when a command fails and made transfer commands select the receiver clone explicitly.

### 1.0.4 · Updated 2026-12-09 12:50 UTC+01:00

1. Split the CLI and VS Code partner transfer into separate actions and explained when to fetch, pull, and use the exercise tags.

### 1.0.3 · Updated 2026-12-09 12:34 UTC+01:00

1. Replaced the Python launchers for database work with direct SQLcl and SQL*Plus commands in both modes.

### 1.0.2 · Updated 2026-12-09 12:28 UTC+01:00

1. Clarified what setup creates, what the migration deploys, and how to open the app and sign in.

### 1.0.1 · Updated 2026-12-09

1. Clarified the two ways to start the exercise and the completed-app shortcut.
2. Moved package links to the deployment steps and removed internal project records from the introduction.

### 1.0.0 · Updated 2026-12-09 11:55 UTC+01:00

1. Linked both modes to Foundation desktop and Podman prerequisites.
2. Added the shared lab readiness check before the migration and browser target writes.
