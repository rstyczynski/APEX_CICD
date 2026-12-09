# E.29 live demonstration and slide walkthrough

The slide map documents the original handover. The operating sequence below is the current four-chapter E.29 lesson. The [advanced Foundation migration exercise](../../docs/training/advanced-foundation-migration/design.md) carries forward the maintenance-window replay.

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

Bring a Hello/World Home page update from the 2.x partner into the 1.x receiver. You deploy twice so you can see the page before and after the change on the same APEX app.

1. **Prepare the lab.** Set up the training target for app `829003`.
2. **Bring in the partner change.** Fetch the partner commit and cherry-pick the Home page change onto your receiving exercise branch.
3. **Review the pull request.** Open your own practice PR, review the Home page diff in GitHub, and merge it into your exercise base branch.
4. **Install the baseline with 1.1.4.** Deploy the original app with SQLcl PROJECT. Sign in as `LAB_USER` and confirm that app `829003` shows **Create greeting**. This is the before state.
5. **Apply the partner update with 1.2.1.** Deploy the receiver’s published update ZIP to the same app `829003`. Reload it and confirm the button now says **Save partner greeting**.

Choose CLI or VS Code with the mode switch and start at Chapter 1.

## From partner pull request to running app {#reviewed-release-path}

A **pull request (PR)** proposes merging changes from a **head branch** into a **base branch**. In both modes, you cherry-pick the 2.x Home page change into the 1.x receiver, publish two branches for your run, then open and review your own PR. The head holds your cherry-pick. The base starts at the receiver’s original training tag and receives the change when you merge. This follows the [E.28 receiving PR exercise](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/).

![E.29 receiving PR flow. Fetch training/e29/page from the 2.x partner, cherry-pick it onto the local receiving branch, and push it as the PR head. Publish the original receiver baseline as the PR base. Open, review, and merge the PR into that run’s base.](receiving-pr-workflow.png)

A **Git tag** names a specific commit. A **GitHub release** publishes downloadable assets for that tag, including the SQLcl PROJECT package. In chapter 4, verify the downloaded package against the tagged revision, deploy it through SQLcl, then confirm that the Home page shows **Save partner greeting**.

## 1. Prepare the exact application and toolchain

The receiver is [APEX_CICD_E.29](https://github.com/rstyczynski/APEX_CICD_E.29); the partner is [APEX_CICD_E.29_Foundation_2x](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x). Both are public synthetic training repositories. Progress stays in APEX_CICD. The E.28 handoff uses the merged [1.x receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1) and [2.x source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2). The new native source derives from the actual root app/schema, rather than relabeling E.28's plain SQL fixture as a deployed APEX app.

Native replay uses the local Oracle 23.26.3/APEX 24.2 host, Java 21 and qualified SQLcl **25.4.1.0, build 25.4.1.022.0618**. The selected Git state's `.dbtools/project.config.json` must agree with the executing release. Read the actual release/build before every native operation. A newer executable or manually edited version field does not qualify it. [Oracle PROJECT documentation](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/project.html) defines native export, stage, verify, release, packaging and deployment. Use slashless staging branches because this pinned client has an observed slash-path verification defect.

The [shared lab prerequisites](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup) create the `E1_DEV_C` APEX workspace and your `LAB_USER` sign-in account. The exercise creates a separate database schema called `E29_QUALIFIED` and deploys app `829003` to that workspace. After deployment, open [app 829003](http://127.0.0.1:8080/ords/f?p=829003:1) in your browser and sign in as `LAB_USER` with the password you chose during setup. The training release was built from the application in the original author's `E29_AUTHOR` schema.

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

Continue when you see `E29_TOOLCHAIN_READY`. Keep this Bash session open through Chapter 4. If you switch to another terminal, run the check there too.

### Get the progress checkout

The progress repository supplies the SQL and validation helpers. The two Foundation repositories supply the application sources. The walkthrough tag pins the scripts to this edition. The sparse checkout retrieves the operating files without the archived chat. For the pull request exercise, sign in with a GitHub account that has write access to the E.29 receiver. Choose a new exercise folder for each replay.

```bash
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-lesson.XXXXXX") &&
git clone --depth 1 --filter=blob:none --sparse \
  --branch training/e29/walkthrough-v2.1.1 \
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

Keep the existing semantic subject or edit its description. Add a blank line and append `(cherry picked from commit ID)`. Replace `ID` with the full source commit ID you copied from the row tagged `training/e29/page`. Choose **Commit** at the bottom of the editor. If VS Code asks whether to save changes to `COMMIT_EDITMSG`, choose **Save** to keep the source line and finish the amendment.

![Commit message with the full source trailer.](screenshots/13-vscode-source-trailer.png){style="--preview-width: 41.67%"}

![Commit the edited message.](screenshots/steps/amend-button.png){style="--preview-width: 25.79%"}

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

Continue in the Bash session you used in the previous chapters, with the receiving exercise branch checked out. In VS Code, run the commands below in the integrated Bash terminal.

```bash
cd "$E29_WORK/APEX_CICD_E.29"
```

### 1. Push the PR base

The receiver’s shared `main` already contains the Home page change. Push the commit tagged `training/e29/page-base` as your PR base. The `refs/heads/` prefix tells Git to create a branch from the tag.

```bash
suffix=${E29_WORK##*.}

git push origin \
  "training/e29/page-base:refs/heads/main-e29-$suffix"
```

`${E29_WORK##*.}` takes the part of the exercise folder path after the last dot and stores it in `suffix`. For a folder named `e29-lesson.BTrc2N`, both practice branches end in `BTrc2N`.

### 2. Push your cherry-pick as the PR head

From your receiving exercise branch, push its current commit to the PR head for this run.

```bash
git push origin \
  "HEAD:refs/heads/receive-e29-$suffix"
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

Use GitHub’s web interface for the review. The `--web` option opens the PR you just created in your browser.

```bash
gh pr view "$E29_PR_URL" --web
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

## 4. Deploy the baseline and Home page update {#deploy-the-reviewed-page-and-verify-its-greeting}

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

Run this once on the empty schema from Chapter 1 to install the 1.1.4 ZIP. If SQLcl reports `Unknown connection e29_target`, finish [schema and connection setup](#create-the-migration-schema-and-save-its-sqlcl-connection) in this Bash session, then retry the deploy. If your app already shows **Create greeting**, go to [Confirm the baseline](#confirm-the-baseline). If it shows **Save partner greeting**, pick up at [Confirm the Home page update](#confirm-the-home-page-update).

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

::: {.e29-home-checkpoint .e29-home-baseline}
![Baseline APEX Home page with the Create greeting button outlined.](screenshots/original-home.png)<span class="e29-control-outline" aria-hidden="true"></span>
:::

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

Deploy 1.2.1 to the same app. Continue after SQLcl reports `Liquibase: Update has been successful`.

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

### Confirm the Home page update

Reload [app 829003](http://127.0.0.1:8080/ords/f?p=829003:1). If prompted, sign in as `LAB_USER` with the password you used for [the baseline](#confirm-the-baseline). On the prepared lab Mac, run this in a private terminal to display it.

```bash
cat "$HOME/projects/APEX_CICD/.local-apex/e1-secrets.json" |
  python3 -c 'import json, sys; print(json.load(sys.stdin)["LAB_USER"])'
```

If you set up your own lab, use the `LAB_USER` password you entered during [Foundation lab setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup).

Confirm the browser tab title is **Hello/World - partner update** and the Home page button reads **Save partner greeting**.

::: {.e29-home-checkpoint}
![Updated APEX Home page with the Save partner greeting button outlined.](screenshots/updated-home.png)<span class="e29-control-outline" aria-hidden="true"></span>
:::

Once you see **Save partner greeting**, you have finished E.29.

## Cleanup

Run these commands after finishing if you want to remove the lab app and schema created by this exercise. Keep the target if you plan to use it for the advanced exercise. Close the app and save any nonsecret logs first. The SQL below checks app ownership and workspace membership before removing the exercise app and schema. Podman runs that SQL using the local database administrator. The Bash block selects the app and schema by the ownership marker created during this exercise.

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
    *) exit 1 ;;
  esac
  test ! -f "$E29_WORK/private/E29_QUALIFIED.owned" || exit 1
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

### 2.1.1 · Updated 2026-12-09 23:05 UTC+01:00

1. Removed the unrelated v1.1.3 checkout in VS Code. Select the verified `training-bug69-legacy` tag for the 1.1.4 baseline package. [BUG-169](../../BUGS.md#bug-169--e29-vs-code-selects-an-unrelated-baseline-tag)
2. Put the **Save** action directly after **Commit** so the cherry-pick attribution is retained. [BUG-170](../../BUGS.md#bug-170--e29-vs-code-amend-step-omits-the-save-prompt)

### 2.1.0 · Updated 2026-12-09 22:41 UTC+01:00

1. Added the shared practice PR flow to VS Code. Both modes publish exercise branches, open and review their own PR in GitHub, and merge it. [BUG-168](../../BUGS.md#bug-168--e29-vs-code-learners-do-not-create-their-own-pr)

### 2.0.4 · Updated 2026-12-09 22:28 UTC+01:00

1. Added a numbered overview in both modes explaining why 1.1.4 installs the baseline and 1.2.1 updates the same APEX app. [BUG-167](../../BUGS.md#bug-167--e29-introduction-does-not-explain-the-two-deployments)

### 2.0.3 · Updated 2026-12-09 22:26 UTC+01:00

1. Restored optional cleanup as a chapter-level section with its own table-of-contents entry. [BUG-166](../../BUGS.md#bug-166--e29-cleanup-is-missing-from-chapter-navigation)

### 2.0.2 · Updated 2026-12-09 22:25 UTC+01:00

1. Added an annotated baseline Home page screenshot showing **Create greeting** before the partner update. [BUG-165](../../BUGS.md#bug-165--e29-baseline-check-has-no-marked-screenshot)

### 2.0.1 · Updated 2026-12-09 22:23 UTC+01:00

1. Linked every historical changelog item to its fixed bug record, preserving the original dates and wording.
2. Updated the [tutorial quality guide](../../docs/tutorial-quality-guide.md#learner-first-review) with the review checks learned from this replay.
3. Indexed the earlier E.29 defects that were already tracked before the numbered walkthrough history. [BUG-61](../../BUGS.md#bug-61--progress-checkout-omits-the-required-evidence-branch) · [BUG-62](../../BUGS.md#bug-62--migration-commands-continue-after-an-unexpected-interruption-result) · [BUG-63](../../BUGS.md#bug-63--vs-code-readers-cannot-see-the-required-native-commands) · [BUG-64](../../BUGS.md#bug-64--retained-browser-case-invites-a-second-submission) · [BUG-65](../../BUGS.md#bug-65--partner-checkout-is-early-in-cli-and-absent-in-vs-code) · [BUG-66](../../BUGS.md#bug-66--vs-code-operations-lack-adjacent-screenshots) · [BUG-67](../../BUGS.md#bug-67--standalone-chapter-9-uses-an-undefined-checkout-path) · [BUG-68](../../BUGS.md#bug-68--two-gallery-links-target-a-retired-requirement-heading) · [BUG-69](../../BUGS.md#bug-69--concurrent-greeting-writers-can-associate-another-sessions-row) · [BUG-70](../../BUGS.md#bug-70--native-deployment-accepts-a-directory-without-project-metadata-at-preflight) · [BUG-71](../../BUGS.md#bug-71--e29-walkthrough-screenshots-render-too-large) · [BUG-74](../../BUGS.md#bug-74--e29-manual-lacks-an-introduction-to-the-reviewed-release-path) · [BUG-82](../../BUGS.md#bug-82--e29-page-replay-and-migration-still-disable-automatic-tag-following) · [BUG-92](../../BUGS.md#bug-92--e29-fresh-git-clone-cannot-commit-the-page-transfer-without-a-configured-identity) · [BUG-93](../../BUGS.md#bug-93--e29-fresh-browser-replay-starts-after-the-required-baseline-deployment) · [BUG-94](../../BUGS.md#bug-94--e29-cleanup-can-delete-its-checkout-before-using-the-cleanup-helper) · [BUG-95](../../BUGS.md#bug-95--e29-failed-target-preparation-leaves-an-unusable-role-file)

### 2.0.0 · Updated 2026-12-09 22:15 UTC+01:00

1. Ended the core walkthrough at the Home page update in Chapter 4. [BUG-162](../../BUGS.md#bug-162--e29-the-page-transfer-lesson-continued-past-its-intended-finish)
2. Moved Chapters 5–8 to the [advanced Foundation migration exercise](../../docs/training/advanced-foundation-migration/design.md). [BUG-163](../../BUGS.md#bug-163--e29-the-advanced-migration-had-no-separate-exercise-or-backlog-item)
3. Kept cleanup optional and retained the former browser replay in the [1.2.20 lesson source](https://github.com/rstyczynski/APEX_CICD/blob/training/e29/walkthrough-v1.2.20/progress/E.29/sprint_E.29_lesson.md#resume-the-prepared-before-and-after-browser-case). [BUG-164](../../BUGS.md#bug-164--e29-cleanup-and-the-historical-browser-replay-extended-the-core-finish)

### 1.2.20 · Updated 2026-12-09 22:01 UTC+01:00

1. Put the `LAB_USER` sign-in instructions and saved password command at the Home page update check. [BUG-160](../../BUGS.md#bug-160--e29-the-updated-home-page-check-omitted-its-sign-in-details)
2. Added an annotated screenshot showing the updated Home page button. [BUG-161](../../BUGS.md#bug-161--e29-the-updated-home-page-had-no-marked-expected-result)

### 1.2.19 · Updated 2026-12-09 22:00 UTC+01:00

1. Replaced the extra greeting setup and prior test results in Chapter 4 with a browser check of the deployed Home page. [BUG-159](../../BUGS.md#bug-159--e29-chapter-4-asked-learners-to-prepare-data-for-a-different-exercise)

### 1.2.18 · Updated 2026-12-09 21:57 UTC+01:00

1. Added a command to display the saved `LAB_USER` password on the prepared lab Mac. [BUG-158](../../BUGS.md#bug-158--e29-instructions-missed-the-saved-password-on-the-prepared-mac)

### 1.2.17 · Updated 2026-12-09 21:51 UTC+01:00

1. Explained where to get the `LAB_USER` password at the baseline sign-in. [BUG-157](../../BUGS.md#bug-157--e29-baseline-sign-in-named-the-account-without-the-password-source)

### 1.2.16 · Updated 2026-12-09 21:40 UTC+01:00

1. Pinned both setup routes to the source tag for this published walkthrough, including the scripts needed by a fresh clone. [BUG-156](../../BUGS.md#bug-156--e29-a-clean-clone-was-missing-three-setup-files)

### 1.2.15 · Updated 2026-12-09 21:36 UTC+01:00

1. Explained that a reset requires a new saved SQLcl connection and linked the missing-connection error back to setup. [BUG-155](../../BUGS.md#bug-155--e29-reset-recovery-omitted-the-saved-sqlcl-connection)

### 1.2.14 · Updated 2026-12-09 21:27 UTC+01:00

1. Added expected SQLcl output for the initial 1.1.4 baseline deployment and a successful rerun. [BUG-154](../../BUGS.md#bug-154--e29-the-baseline-example-omitted-expected-deployment-output)

### 1.2.13 · Updated 2026-12-09 21:24 UTC+01:00

1. Reduced baseline installation to the SQLcl version check and direct `PROJECT DEPLOY`, with resume instructions in the lesson text. [BUG-153](../../BUGS.md#bug-153--e29-baseline-deployment-accumulated-a-custom-state-wrapper)

### 1.2.12 · Updated 2026-12-09 21:23 UTC+01:00

1. Put baseline download, installation, and confirmation before preparation of the Home page update in both modes. [BUG-152](../../BUGS.md#bug-152--e29-the-home-page-update-was-prepared-before-learners-confirmed-the-baseline)

### 1.2.11 · Updated 2026-12-09 21:19 UTC+01:00

1. Made the baseline step install only on an empty target and print the correct resume point for a previously installed app. [BUG-151](../../BUGS.md#bug-151--e29-the-baseline-step-had-no-clear-state-check-on-rerun)

### 1.2.10 · Updated 2026-12-09 21:16 UTC+01:00

1. Explained how to resume Chapter 4 when the baseline or Home page update is already installed, and clarified the baseline refusal message. [BUG-150](../../BUGS.md#bug-150--e29-a-retained-app-produced-an-unclear-baseline-refusal)

### 1.2.9 · Updated 2026-12-09 21:02 UTC+01:00

1. Moved the lab check and schema initialization to Chapter 1 before cloning the application repositories. [BUG-149](../../BUGS.md#bug-149--e29-the-lab-could-fail-after-the-learner-had-completed-git-work)

### 1.2.8 · Updated 2026-12-09 20:58 UTC+01:00

1. Moved schema provisioning into a Bash file beside the SQL and replaced the inline block with one command. [BUG-148](../../BUGS.md#bug-148--e29-the-walkthrough-pasted-provisioning-internals-into-the-learners-shell)

### 1.2.7 · Updated 2026-12-09 20:54 UTC+01:00

1. Explained how to continue when the schema setup has already run, and replaced its silent refusal with a message. [BUG-147](../../BUGS.md#bug-147--e29-repeating-schema-setup-failed-silently)

### 1.2.6 · Updated 2026-12-09 20:15 UTC+01:00

1. Explained why the receiver fetches the partner change and why baseline deployment uses a separate clone. [BUG-146](../../BUGS.md#bug-146--e29-the-walkthrough-made-fetch-and-clone-look-interchangeable)

### 1.2.5 · Updated 2026-12-09 20:11 UTC+01:00

1. Cloned the partner directly at the baseline tag in CLI mode and removed the redundant tag fetch. [BUG-145](../../BUGS.md#bug-145--e29-the-baseline-clone-repeated-tag-selection)

### 1.2.4 · Updated 2026-12-09 20:04 UTC+01:00

1. Removed the standalone Bash setup block and created the private SQLcl folder during the schema setup. [BUG-143](../../BUGS.md#bug-143--e29-sqlcl-home-setup-was-a-separate-bash-exercise)
2. Reused the same read-only SQLcl checks in the deployment and browser exercises. [BUG-144](../../BUGS.md#bug-144--e29-deployment-and-browser-examples-duplicated-read-only-sqlcl-checks)

### 1.2.3 · Updated 2026-12-09 18:38 UTC+01:00

1. Put `PROJECT DEPLOY` directly in all seven release steps and shortened the baseline and Home page deployment blocks. [BUG-142](../../BUGS.md#bug-142--e29-release-deployment-commands-were-buried-in-bash-scaffolding)

### 1.2.2 · Updated 2026-12-09 18:33 UTC+01:00

1. Made the Bash provisioning action explicit, folded Chapter 4 SQL references, and showed the expected SQLcl connection confirmation. [BUG-141](../../BUGS.md#bug-141--e29-schema-provisioning-mixed-reference-sql-and-learner-action)

### 1.2.1 · Updated 2026-12-09 18:31 UTC+01:00

1. Showed the macOS PATH setup before the startup tool check and added a lab check immediately after cloning the progress checkout. [BUG-140](../../BUGS.md#bug-140--e29-tool-path-and-lab-checks-appeared-too-late)

### 1.2.0 · Updated 2026-12-09 18:22 UTC+01:00

1. Added one startup tool check for CLI and VS Code before cloning, with numbered PATH and version results and recovery through Foundation prerequisites. [BUG-138](../../BUGS.md#bug-138--e29-required-tools-and-pinned-builds-were-not-validated-at-startup)
2. Used SQLcl directly from PATH for native commands. [BUG-139](../../BUGS.md#bug-139--e29-native-examples-assumed-a-private-sqlcl-executable-path)

### 1.1.18 · Updated 2026-12-09 18:19 UTC+01:00

1. Showed how to export the pinned tool cache path in a new Bash session before running the lab check. [BUG-137](../../BUGS.md#bug-137--e29-the-lab-check-rejected-a-new-shell-before-reporting-tool-availability)

### 1.1.17 · Updated 2026-12-09 18:18 UTC+01:00

1. Used the saved progress checkout path for the Chapter 4 lab check so it works from either exercise checkout or their parent. [BUG-136](../../BUGS.md#bug-136--e29-the-lab-check-depended-on-the-wrong-relative-directory)

### 1.1.16 · Updated 2026-12-09 18:17 UTC+01:00

1. Explained the purpose of each Chapter 4 step from release selection to the browser checkpoint. [BUG-135](../../BUGS.md#bug-135--e29-chapter-4-steps-lacked-a-purpose)

### 1.1.15 · Updated 2026-12-09 18:14 UTC+01:00

1. Explained why the exercise uses release ZIPs to deploy the Home page after the cherry-pick and PR. [BUG-134](../../BUGS.md#bug-134--e29-the-zip-deploy-looked-like-a-second-way-to-cherry-pick)

### 1.1.14 · Updated 2026-12-09 18:12 UTC+01:00

1. Removed the optional pull after cloning the partner repository. The release steps fetch the tags they need. [BUG-133](../../BUGS.md#bug-133--e29-the-partner-was-pulled-immediately-after-a-fresh-clone)

### 1.1.13 · Updated 2026-12-09 18:09 UTC+01:00

1. Reduced the optional partner sync to one fast-forward pull. [BUG-132](../../BUGS.md#bug-132--e29-optional-partner-synchronization-used-redundant-bash-tests)

### 1.1.12 · Updated 2026-12-09 16:57 UTC+01:00

1. Wrapped the CLI partner clone command to show its URL and destination on separate lines. [BUG-131](../../BUGS.md#bug-131--e29-the-partner-clone-command-exceeded-the-terminal-block-width)

### 1.1.11 · Updated 2026-12-09 16:57 UTC+01:00

1. Simplified the CLI merge command to pass the PR URL directly. [BUG-130](../../BUGS.md#bug-130--e29-the-merge-command-added-a-distracting-shell-guard)

### 1.1.10 · Updated 2026-12-09 16:56 UTC+01:00

1. Run the CLI cherry-pick and PR steps from the receiver checkout, use `suffix` for both branch names, and load support files from the progress checkout. [BUG-129](../../BUGS.md#bug-129--e29-cli-transfer-instructions-ran-from-the-support-checkout)

### 1.1.9 · Updated 2026-12-09 16:52 UTC+01:00

1. Named the shared branch suffix once and reused it in the CLI commands. [BUG-128](../../BUGS.md#bug-128--e29-practice-branch-names-repeated-the-suffix-expression)

### 1.1.8 · Updated 2026-12-09 16:33 UTC+01:00

1. Explained how the exercise folder suffix is used to name both PR branches. [BUG-127](../../BUGS.md#bug-127--e29-practice-branch-isolation-lacked-an-explanation)

### 1.1.7 · Updated 2026-12-09 14:04 UTC+01:00

1. Showed the full Conversation and Files changed pages from the same practice PR. [BUG-126](../../BUGS.md#bug-126--e29-pr-screenshots-omitted-the-full-review-context)

### 1.1.6 · Updated 2026-12-09 14:02 UTC+01:00

1. Explained how to review the CLI exercise PR in GitHub’s web interface and added a Files changed screenshot. [BUG-125](../../BUGS.md#bug-125--e29-the-cli-pr-review-omitted-the-github-web-interaction)

### 1.1.5 · Updated 2026-12-09 13:58 UTC+01:00

1. Simplified the PR base push to use the lightweight baseline tag directly. [BUG-124](../../BUGS.md#bug-124--e29-the-pr-base-refspec-peeled-a-lightweight-tag-unnecessarily)

### 1.1.4 · Updated 2026-12-09 13:56 UTC+01:00

1. Put the PR branch names directly in the CLI commands. [BUG-123](../../BUGS.md#bug-123--e29-pr-branch-aliases-obscured-the-names-github-would-show)

### 1.1.3 · Updated 2026-12-09 13:55 UTC+01:00

1. Simplified the CLI PR pushes to use the receiver checkout path directly and report errors through Git. [BUG-122](../../BUGS.md#bug-122--e29-pr-push-examples-masked-native-git-path-errors)

### 1.1.2 · Updated 2026-12-09 13:51 UTC+01:00

1. Simplified the CLI PR setup by pushing the tagged commit directly as the trainee’s base branch. [BUG-121](../../BUGS.md#bug-121--e29-pr-base-setup-introduced-unnecessary-local-branch-preparation)

### 1.1.1 · Updated 2026-12-09 13:43 UTC+01:00

1. Replaced the receiving PR diagram with a draw.io export that uses the same visual style as E.28. [BUG-120](../../BUGS.md#bug-120--e29-the-receiving-pr-diagram-did-not-follow-the-established-visual-model)

### 1.1.0 · Updated 2026-12-09 13:36 UTC+01:00

1. Added an E.29 receiving PR diagram and a CLI exercise to publish, open, review, and merge the trainee’s own PR. [BUG-114](../../BUGS.md#bug-114--e29-cli-reviews-a-historical-pr-without-creating-a-trainee-pr)

### 1.0.9 · Updated 2026-12-09 13:23 UTC+01:00

1. Streamlined the CLI transfer to the Git actions and the content review, removing the repeated branch, tag, and source comparisons. [BUG-119](../../BUGS.md#bug-119--e29-repeated-git-assertions-obscured-the-received-content)

### 1.0.8 · Updated 2026-12-09 13:21 UTC+01:00

1. Removed the redundant commit-attribution check from the CLI route and renumbered its remaining transfer steps. [BUG-118](../../BUGS.md#bug-118--e29-the-cli-required-a-redundant-cherry-pick-attribution-assertion)

### 1.0.7 · Updated 2026-12-09 13:17 UTC+01:00

1. Split full-message and recent-history inspection into separate CLI steps and explained how to amend the pick or add a follow-up commit. [BUG-117](../../BUGS.md#bug-117--e29-commit-inspection-and-message-editing-lacked-separate-steps)

### 1.0.6 · Updated 2026-12-09 12:59 UTC+01:00

1. Explained that cherry-pick creates a local commit and showed how to read or edit its semantic message while preserving source attribution. [BUG-116](../../BUGS.md#bug-116--e29-cherry-pick-hid-its-commit-and-semantic-message-behavior)

### 1.0.5 · Updated 2026-12-09 12:55 UTC+01:00

1. Kept the terminal open when a command fails and made transfer commands select the receiver clone explicitly. [BUG-113](../../BUGS.md#bug-113--e29-can-fetch-from-the-wrong-checkout-and-close-the-training-shell)

### 1.0.4 · Updated 2026-12-09 12:50 UTC+01:00

1. Split the CLI and VS Code partner transfer into separate actions and explained when to fetch, pull, and use the exercise tags. [BUG-112](../../BUGS.md#bug-112--e29-combines-distinct-partner-transfer-actions-in-one-step)

### 1.0.3 · Updated 2026-12-09 12:34 UTC+01:00

1. Replaced the Python launchers for database work with direct SQLcl and SQL*Plus commands in both modes. [BUG-111](../../BUGS.md#bug-111--e29-routes-learner-sqlcl-commands-through-a-python-launcher)

### 1.0.2 · Updated 2026-12-09 12:28 UTC+01:00

1. Clarified what setup creates, what the migration deploys, and how to open the app and sign in. [BUG-115](../../BUGS.md#bug-115--e29-setup-jargon-obscured-the-learners-apex-sign-in)

### 1.0.1 · Updated 2026-12-09

1. Clarified the two ways to start the exercise and the completed-app shortcut. [BUG-107](../../BUGS.md#bug-107--e29-learner-introduction-includes-sprint-evidence-and-credential-history) · [BUG-108](../../BUGS.md#bug-108--e29-shortcut-uses-an-unclear-retained-app-label)
2. Moved package links to the deployment steps and removed internal project records from the introduction. [BUG-106](../../BUGS.md#bug-106--e29-introduction-exposes-design-and-acceptance-records) · [BUG-109](../../BUGS.md#bug-109--e29-receiving-pull-request-explanation-ends-with-a-detached-e28-link) · [BUG-110](../../BUGS.md#bug-110--e29-leads-with-internal-bug-releases-and-verification-history)

### 1.0.0 · Updated 2026-12-09 11:55 UTC+01:00

1. Linked both modes to Foundation desktop and Podman prerequisites. [BUG-105](../../BUGS.md#bug-105--e29-and-e30-assume-a-preprovisioned-learner-desktop)
2. Added the shared lab readiness check before the migration and browser target writes. [BUG-105](../../BUGS.md#bug-105--e29-and-e30-assume-a-preprovisioned-learner-desktop)
