# Partner branches and releases {#partner-branches-receiving-reviews-and-native-releases}

You maintain the receiving team’s Hello/World app. A partner adds an 80-character World-name limit. The change adds a `WORLD_NAME_POLICY` table and makes `LAB_RUNTIME` read it before saving a greeting. You will receive both changes in one feature PR, promote the checked release, and confirm the limit in the same app where you installed the baseline.

1. Install the same 1.1.4 baseline used in E.29 and confirm it in APEX.
2. Cherry-pick the partner’s table and PL/SQL change into a receiving feature branch.
3. Stage and verify the source with SQLcl PROJECT. Review and merge the feature PR, then promote `develop` → `release` → `main`.
4. Package native version 1.3.0 from the tagged `main` commit, deploy it, and verify that an 80-character name is saved, an 81-character name is refused, and the original greeting is preserved.

## From partner change to running app {#reviewed-release-path}

<div id="model" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="understand-the-git-and-github-features-in-this-lesson" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="recover-from-the-observed-failures" class="chapter-anchor-alias" aria-hidden="true"></div>

![The partner feature enters the receiver through a feature PR, advances through develop, release and main, and returns to develop.](branching-model.png){style="--preview-width: 100%"}

The receiving `feature/name-limit` starts from `develop`. The feature PR checks the incoming change as a unit. The release PR checks the candidate on `release`. The main PR puts that tested source and its frozen distribution on `main`. The return PR brings the delivered history back to `develop`, so the next feature starts from the released state.

The practice receiver’s baseline and delivery tags are `v1.0.0` and `v1.1.0`. The matching SQLcl package versions are 1.1.4 and 1.3.0. These tags belong to the trainer’s exercise repositories. The package version identifies the native release inside the ZIP.

::: {.cli}

[Previous lesson · E.29 APEX page transfer and migration (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli)

:::

::: {.vscode}

[Previous lesson · E.29 APEX page transfer and migration (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode)

:::

## 1. Prepare the lab and install the baseline {#baseline}

<div id="prepare-one-isolated-training-workspace" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="acquire-the-actual-repositories-and-inspect-the-baseline" class="chapter-anchor-alias" aria-hidden="true"></div>

Use a fresh exercise folder. Follow E.29 through **Confirm the baseline**.

::: {.cli}

[E.29 Chapter 1 · Prepare the lab and install the baseline (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli#prepare-the-exact-application-and-toolchain)

:::

::: {.vscode}

[E.29 Chapter 1 · Prepare the lab and install the baseline (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode#prepare-the-exact-application-and-toolchain)

:::

E.29 supplies the tool check, PDB setup, saved connection `e29_target`, app `829003`, the target mapping and the exact 1.1.4 ZIP. Keep that Bash session open. If you already finished the E.29 page update, clean up that run in E.29 before starting a fresh baseline.

On the local lab, open [Hello/World app 829003](http://127.0.0.1:8080/ords/f?p=829003:1). With your own PDB, use the app link E.29 initialization printed. Sign in as `LAB_USER` with the password you entered during the E.29 lab setup or received from your lab operator. Confirm that the Home page shows **Create greeting**, then check that Greeting history includes **Hello World**.

::: {.vscode}

Use the same isolated **Dark Modern** VS Code window and integrated Bash terminal from E.29. If you need a new window, follow [E.29’s training-window setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode#set-up-the-training-window) and the E.29 tool check in that terminal before initialization. Use Source Control to inspect the two SQL files. Run the Git, GitHub CLI and SQLcl commands below in the integrated terminal.

:::

## 2. Receive the partner’s name-limit change {#partner}

<div id="inspect-the-original-feature-and-the-refusalrevalidation-loop" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="map-partner-tags" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="follow-both-linked-transfers-and-their-selected-order" class="chapter-anchor-alias" aria-hidden="true"></div>

Get the assigned receiving and partner repositories, the source PR URL, and the E.30 materials checkout from your trainer. The receiver is dedicated to your run. Its `main`, `release` and `develop` start at `v1.0.0`, which uses the unchanged E.29 project from `training-bug69-legacy` with the E.30 receiving workflow. The partner published the reviewed single-commit change on `feature/name-limit`. [Trainer preparation](sprint_E.30_name_limit_setup.md)

### Clone your receiver

Use the GitHub `owner/repository` for each repository. Give the absolute path to the checkout of the E.30 materials, where the trainer supplied the verification SQL.

```bash
read -r -p "Receiving owner/repository: " E30_RECEIVER
read -r -p "Partner owner/repository: " E30_PARTNER
read -r -p "Partner source PR URL: " E30_SOURCE_PR
read -r -p "E.30 materials checkout path: " E30_PROGRESS
E30_CHECK="$E30_PROGRESS/sprint-work/E.30/name-limit/check-release.sql"

test -d "$E29_WORK" && test -d "$E29_SQL_HOME" &&
  test -r "$E29_MAPPING" && test -r "$E30_CHECK" &&
  gh repo clone "$E30_RECEIVER" "$E29_WORK/receiver" &&
  cd "$E29_WORK/receiver"
```

::: {.vscode}

With the `code` command on PATH, open the receiver in a separate editor window. Keep the original integrated Bash session open so it retains the E.29 connection and mapping variables. In Explorer, open `src/database/e29_author/tables/world_name_policy.sql` once the cherry-pick is complete.

```bash
code --new-window .
```

![Explorer shows the disposable receiver and the selected policy-table source.](name-limit-vscode-source.png){style="--preview-width: 100%"}

:::

Continue the terminal steps in the original Bash session in the receiver.

### Fetch the partner branch

Run this in the receiver. The fetch writes the selected branch to a named remote-tracking ref. Normal Git tag following stays enabled.

```bash
git remote add partner "https://github.com/$E30_PARTNER.git" &&
  git fetch partner feature/name-limit
```

### Compare the source before applying it

The list should contain one commit and the diff should change `tables/world_name_policy.sql` and `package_bodies/lab_runtime.sql`. The table can hold one override. The package uses 80 when the table is empty and checks the trimmed World entry before inserting history.

```bash
git --no-pager log --oneline v1.0.0..partner/feature/name-limit
git --no-pager diff v1.0.0...partner/feature/name-limit -- src
```

### Start from the baseline on develop

Set a repository-local training identity so the cherry-pick works on a fresh machine. The checks stop this practice run if the assigned receiver has already advanced.

```bash
git config user.name "Foundation Training" &&
  git config user.email foundation-training@example.invalid &&
  test "$(git rev-parse origin/develop origin/release origin/main | sort -u)" = \
    "$(git rev-parse 'v1.0.0^{commit}')" &&
  git switch -c develop --track origin/develop &&
  git switch -c feature/name-limit
```

### Cherry-pick the change

`-x` includes the partner commit’s identity in the new commit. Compare the complete result with `develop` before generating any release files.

```bash
git cherry-pick -x partner/feature/name-limit &&
  git --no-pager log -1 &&
  git --no-pager diff develop...HEAD
```

::: {.vscode}

![The VS Code Bash terminal shows the partner commit attribution and both received source files.](name-limit-vscode-receive.png){style="--preview-width: 100%"}

:::

## 3. Review and promote the release {#patch}

<div id="promote-a-patch-through-release-to-tagged-main" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="native-minor-source-and-boundaries" class="chapter-anchor-alias" aria-hidden="true"></div>

### Stage and verify the committed source

The slash in `feature/name-limit` is part of the published branch name. Use a short-lived, slashless local branch for SQLcl staging because the pinned client has a known slash-path issue. Stage the committed source against the local `develop` baseline, then check the candidate.

```bash
e29_check_project &&
  git switch -c stage-name-limit &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project stage -branch-name develop
project verify -compared-branch-name develop -verbose
exit
SQL
```

Continue when PROJECT reports zero verification errors. Open `dist/releases/next/changes/stage-name-limit/stage.changelog.xml` and confirm `tables/world_name_policy.sql` precedes `package_bodies/lab_runtime.sql`. SQLcl places the table change before the package that reads it.

::: {.vscode}

![The VS Code Bash terminal shows the 36 baseline changesets, zero verification errors, and the table before the package in the staged changelog.](name-limit-vscode-stage.png){style="--preview-width: 100%"}

:::

### Freeze the 1.3.0 candidate

Record the staged distribution as native release 1.3.0. Commit the generated files, then advance your published feature branch to include that commit.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project release -version 1.3.0
exit
SQL
```

```bash
test -f dist/releases/1.3.0/release.changelog.xml &&
  git add -- .dbtools/project.config.json dist/releases &&
  git commit -m "build: freeze World name-limit release 1.3.0" &&
  git switch feature/name-limit &&
  git merge --ff-only stage-name-limit
```

### Open the receiving PR

Push only the feature branch to your assigned receiver. Link the original partner PR so reviewers can compare the source, the received diff and the staged release.

```bash
git push -u origin feature/name-limit &&
  E30_FEATURE_PR=$(gh pr create --repo "$E30_RECEIVER" \
    --base develop --head feature/name-limit \
    --title "Receive the partner World-name limit" \
    --body "Partner source: $E30_SOURCE_PR. Review WORLD_NAME_POLICY, LAB_RUNTIME and the generated 1.3.0 release.") &&
  gh pr view "$E30_FEATURE_PR" --web
```

In **Files changed**, review the two source objects and the generated change order. The [example receiving PR](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/1/changes) shows both under `src/database/e29_author`. Your PR number and receiver can differ.

::: {.vscode}

![The real receiving PR’s file tree shows world_name_policy.sql and lab_runtime.sql under the source tree, with the frozen distribution above them.](name-limit-hosted-pr-review.jpg){style="--preview-width: 100%"}

:::

Wait for the required receiving check on this PR and merge the reviewed candidate with a merge commit. If GitHub has not started the check, ask the trainer to verify the PR’s workflow event before merging.

```bash
gh pr checks "$E30_FEATURE_PR" --required --watch &&
  gh pr merge "$E30_FEATURE_PR" --merge
```

::: {.vscode}

![Integrated Bash shows the feature PR merged to develop, the successful required check, and the next PR from develop to release.](name-limit-vscode-hosted-prs.png){style="--preview-width: 100%"}

:::

### Promote develop to release

The release PR takes the accepted `develop` tree to `release`. Open the PR, confirm its source and target, and check its required result before merging.

```bash
E30_RELEASE_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base release --head develop --title "Promote the 1.3.0 candidate" \
  --body "Receiving review: $E30_FEATURE_PR.") &&
  gh pr view "$E30_RELEASE_PR" --web
```

```bash
gh pr checks "$E30_RELEASE_PR" --required --watch &&
  gh pr merge "$E30_RELEASE_PR" --merge
```

### Promote release to main

Review the release-to-main PR and merge after its own required check passes.

```bash
E30_MAIN_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base main --head release --title "Deliver the World name-limit release" \
  --body "Checked release candidate: $E30_RELEASE_PR.") &&
  gh pr view "$E30_MAIN_PR" --web
```

```bash
gh pr checks "$E30_MAIN_PR" --required --watch &&
  gh pr merge "$E30_MAIN_PR" --merge
```

## 4. Package, deploy and confirm the change {#deployment}

<div id="observe-the-actual-application-and-saved-greeting" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="validate-the-native-minor-candidate" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="minor" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="native-deployment-mappings-and-sql" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="native-deployment-mapping-and-package-identity" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="native-patch-source-and-observed-deployment" class="chapter-anchor-alias" aria-hidden="true"></div>

### Tag the reviewed main commit

Read the merge commit from the PR and confirm the remote tracking branch is still at that revision. Create the tag in the assigned receiver.

```bash
git fetch origin &&
  E30_MAIN_SHA=$(gh pr view "$E30_MAIN_PR" --json mergeCommit --jq .mergeCommit.oid) &&
  test "$(git rev-parse origin/main)" = "$E30_MAIN_SHA" &&
  git switch --detach origin/main &&
  git tag -a v1.1.0 -m "World name-limit training release" &&
  git push origin refs/tags/v1.1.0
```

### Generate the native ZIP from the tag

SQLcl packages the frozen distribution on the checked-out revision. Continue when it reports `Your artifact has been generated e30-name-limit-1.3.0.zip`.

```bash
git switch --detach v1.1.0 &&
  e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project gen-artifact -name e30-name-limit -version 1.3.0 -format zip
exit
SQL
```

Attach the ZIP to a draft release so you can qualify the exact file before publishing.

```bash
gh release create v1.1.0 artifact/e30-name-limit-1.3.0.zip \
  --repo "$E30_RECEIVER" --verify-tag --draft \
  --title "World name-limit release" --notes "Promoted in $E30_MAIN_PR."
```

### Deploy to the baseline app

Check that the E.29 initialization and baseline installation are complete. This uses the same mapping and saved connection, and installs the ZIP you attached to the release. Look for `Liquibase: Update has been successful`.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/e30-name-limit-1.3.0.zip
exit
SQL
```

### Confirm the greeting and the new limit

Reload [the same APEX app](http://127.0.0.1:8080/ords/f?p=829003:1). If prompted, sign in as `LAB_USER` with the password from the baseline step. Select **Create greeting** with the default entries, then open **Greeting history** from the navigation menu and check the latest row. If the menu is collapsed, open the navigation menu first. The original row remains below the new one. Greeting IDs vary by run.

![Greeting history after the 1.3.0 deployment. The new Hello World row belongs to the lab user and the original row remains below it.](name-limit-greeting-history.png){style="--preview-width: 100%"}

The verification SQL exercises the same PL/SQL used to save a greeting. It saves an 80-character World name, checks the exact history row, and requires error `-20305` for an 81-character name. It also checks that a temporary 79-character override rejects the 80-character name. It rolls back the two SQL-only test entries and the inserted test history. Your browser submission and the baseline greeting remain.

<details>
<summary>View the complete verification SQL</summary>

```sql
set serveroutput on
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback

declare
    override_count number;
    original_id greeting_history.greeting_id%type;
    accepted_id world_entries.entry_id%type;
    rejected_id world_entries.entry_id%type;
    saved_id greeting_history.greeting_id%type;
    saved_text greeting_history.greeting_text%type;
    matches number;
    before_count number;
begin
    select count(*) into override_count from world_name_policy;
    if override_count <> 0 then
        raise_application_error(-20430, 'Expected a fresh policy table without an override');
    end if;

    select min(greeting_id) into original_id
      from greeting_history where greeting_text = 'Hello World';
    if original_id is null then
        raise_application_error(-20431, 'The baseline Hello World row is missing');
    end if;

    select count(*) into before_count from greeting_history;
    savepoint before_boundary;

    insert into world_entries (entry_text) values (rpad('A', 80, 'A'))
        returning entry_id into accepted_id;
    insert into world_entries (entry_text) values (rpad('B', 81, 'B'))
        returning entry_id into rejected_id;

    lab_runtime.record_greeting_with_id(saved_text, saved_id, p_world_id => accepted_id);
    select count(*) into matches from greeting_history
     where greeting_id = saved_id and world_entry_id = accepted_id
       and world_text = rpad('A', 80, 'A');
    if matches <> 1 then
        raise_application_error(-20432, 'The 80-character name did not produce its exact history row');
    end if;

    begin
        lab_runtime.record_greeting_with_id(saved_text, saved_id, p_world_id => rejected_id);
        raise_application_error(-20433, 'The 81-character name was accepted');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;

    select count(*) into matches from greeting_history;
    if matches <> before_count + 1 then
        raise_application_error(-20434, 'Rejection wrote unexpected greeting history');
    end if;

    insert into world_name_policy (policy_id, name_limit) values (1, 79);
    begin
        lab_runtime.record_greeting_with_id(saved_text, saved_id, p_world_id => accepted_id);
        raise_application_error(-20436, 'The package ignored the 79-character override');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;

    rollback to before_boundary;
    select count(*) into matches from greeting_history;
    if matches <> before_count then
        raise_application_error(-20435, 'The boundary check left greeting history behind');
    end if;
    dbms_output.put_line('E30_NAME_LIMIT_PASS: 80 saved, 81 refused, boundary rows rolled back');
end;
/
exit success
```

</details>

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target @"$E30_CHECK"
```

```text
E30_NAME_LIMIT_PASS: 80 saved, 81 refused, boundary rows rolled back
```

::: {.vscode}

![Integrated Bash confirms package generation, the two applied changesets and the passing 80/81 check.](name-limit-vscode-delivery.png){style="--preview-width: 100%"}

:::

Publish the qualified release.

```bash
gh release edit v1.1.0 --repo "$E30_RECEIVER" --draft=false
```

## 5. Return the released history to develop {#return-the-released-state-before-the-next-native-feature}

Create and review a return PR from `main` to `develop`. It brings back the released merge history even if the source tree already matches.

```bash
E30_RETURN_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base develop --head main --title "Return the 1.3.0 release to develop" \
  --body "Delivered as v1.1.0 through $E30_MAIN_PR.") &&
  gh pr view "$E30_RETURN_PR" --web
```

```bash
gh pr checks "$E30_RETURN_PR" --required --watch &&
  gh pr merge "$E30_RETURN_PR" --merge &&
  git fetch origin &&
  git merge-base --is-ancestor v1.1.0 origin/develop &&
  printf 'Released v1.1.0 is in develop.\n'
```

E.30 is complete when the app can save a normal greeting, SQL confirms both boundary cases, and the released tag is an ancestor of `develop`.

## Cleanup {#cleanup}

<div id="cleanup-and-the-retained-handover" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="cleanup-remove-this-tutorials-training-targets" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="run-target-cleanup" class="chapter-anchor-alias" aria-hidden="true"></div>

Close the app and use E.29’s cleanup chapter to remove this run’s app and schema with the original database settings. If you choose to remove the exercise folder, that also removes the receiving clone. The team’s published release stays in the assigned GitHub repository.

::: {.cli}

[E.29 Cleanup (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli#cleanup)

:::

::: {.vscode}

[E.29 Cleanup (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode#cleanup)

:::

<div id="maintainer-native-sequence-and-complete-sql-source" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="provision-a-local-podman-authoring-clone" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="prepare-the-recorded-native-inputs-on-this-prepared-host" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="fresh-patch-and-minor-replay" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="fresh-migration-regression-sql-in-execution-order" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="regress-the-independent-foundation-and-consumer-migration" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="complete-receiving-fixture-sql" class="chapter-anchor-alias" aria-hidden="true"></div>

::: {.vscode}

![Integrated Bash confirms the four protected merges, the returned tag and the scoped cleanup of the replay target.](name-limit-vscode-return.png){style="--preview-width: 100%"}

:::

[Historical E.30 maintainer replay and evidence](sprint_E.30_increment_demo.md#complete-shared-operating-journey)

<footer id="version-history"><a href="https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.30/sprint_E.30_version_history.md#version-history">2.0.0</a></footer>
