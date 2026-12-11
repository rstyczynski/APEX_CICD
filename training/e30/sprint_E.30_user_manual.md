# Partner branches and releases {#partner-branches-receiving-reviews-and-native-releases}

You maintain the receiving team’s Hello/World app. A partner adds an 80-character World-name limit. The change adds a `WORLD_NAME_POLICY` table and updates the `WORLD_ENTRIES_GUARD` trigger to check a name when it is saved in **World entries**. You will receive both changes in one feature PR, promote the checked release, and confirm the limit in the same app where you installed the baseline.

1. Install the same 1.1.4 baseline used in E.29 and confirm it in APEX.
2. Cherry-pick the partner’s table and PL/SQL change into a receiving feature branch.
3. Stage and verify the source with SQLcl PROJECT. Review and merge the feature PR, then promote `develop` → `release` → `main`.
4. Package native version 1.3.1 from the tagged `main` commit, deploy it, then use **World entries** to see `World` save and `World!` be rejected under a five-character demo limit. The verification SQL also checks the default 80-character boundary and preserves the original greeting.

## From partner change to running app {#reviewed-release-path}

<div id="model" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="understand-the-git-and-github-features-in-this-lesson" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="recover-from-the-observed-failures" class="chapter-anchor-alias" aria-hidden="true"></div>

![The partner feature enters the receiver through a feature PR, advances through develop, release and main, and returns to develop.](branching-model.png){style="--preview-width: 100%"}

The receiver is [APEX_CICD_E.30_Name_Limit_Replay](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay). The partner is [APEX_CICD_E.30_Name_Limit_Partner](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Partner). The partner’s [source pull request](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Partner/pull/2) contains the policy table and World entries trigger.

As in E.29, use branches with a suffix from your exercise folder. E.30 has a feature branch and three practice bases for `develop`, `release`, and `main`. The three bases start at the same 1.1.4 source. Your feature PR brings the change into your develop branch, the next two PRs promote that tree to your main branch, and the return PR brings the released history back to your develop branch.

The diagram shows each branch’s role. In your practice run, build the native ZIP from your own merged main branch.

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

Use the Bash session from Chapter 1. Sign in to GitHub CLI with an account that can push practice branches to the receiver, as in E.29.

### Get the E.30 verification SQL

Clone the fixed materials tag into the exercise folder. The sparse checkout brings in the SQL used in Chapter 4.

```bash
test -d "$E29_WORK" && test -d "$E29_SQL_HOME" && test -r "$E29_MAPPING" &&
  git clone --depth 1 --filter=blob:none --sparse \
    --branch training/e30/name-limit-materials-v2 \
    https://github.com/rstyczynski/APEX_CICD.git "$E29_WORK/e30-materials" &&
  git -C "$E29_WORK/e30-materials" sparse-checkout set --no-cone \
    '/sprint-work/E.30/name-limit/check-release.sql'
```

### Clone the receiver {#clone-your-receiver}

This URL is shared by every run. Your branches will start from the training baseline tag in the clone.

```bash
E30_RECEIVER=rstyczynski/APEX_CICD_E.30_Name_Limit_Replay
E30_PARTNER=rstyczynski/APEX_CICD_E.30_Name_Limit_Partner
E30_SOURCE_PR="https://github.com/$E30_PARTNER/pull/2"
E30_CHECK="$E29_WORK/e30-materials/sprint-work/E.30/name-limit/check-release.sql"

test -r "$E30_CHECK" &&
  git clone "https://github.com/$E30_RECEIVER.git" "$E29_WORK/receiver" &&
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

### Add the partner remote

```bash
git remote add partner "https://github.com/$E30_PARTNER.git"
```

### Fetch the selected partner change {#fetch-the-partner-branch}

Fetch the fixed tag that selects the commit from the source PR.

```bash
git fetch partner tag training/e30/world-entry-limit
```

### Compare the source before applying it

The list contains one commit. Its diff adds `tables/world_name_policy.sql` and updates `triggers/world_entries_guard.sql`. The table can hold one override. The trigger uses 80 when the table is empty and checks a trimmed name when an entry is created or renamed.

```bash
git --no-pager log --oneline v1.0.0..training/e30/world-entry-limit
git --no-pager diff v1.0.0...training/e30/world-entry-limit -- src
```

### Create your practice branches {#start-from-the-baseline-on-develop}

The suffix comes from the fresh exercise folder. Each run has its own feature branch and its own three PR bases. The shared `develop`, `release`, and `main` branches remain available as the completed example. This clone uses the GitHub CLI sign-in from Chapter 1 to authenticate Git pushes.

```bash
E30_SUFFIX=${E29_WORK##*.}
E30_DEVELOP="develop-e30-$E30_SUFFIX"
E30_RELEASE="release-e30-$E30_SUFFIX"
E30_MAIN="main-e30-$E30_SUFFIX"
E30_FEATURE="feature-name-limit-e30-$E30_SUFFIX"
E30_TAG="v1.1.1-e30-$E30_SUFFIX"

git config user.name "Foundation Training" &&
  git config user.email foundation-training@example.invalid &&
  git config --local --add credential.https://github.com.helper "" &&
  git config --local --add credential.https://github.com.helper '!gh auth git-credential' &&
  git branch "$E30_DEVELOP" training/e30/learner-baseline &&
  git branch "$E30_RELEASE" training/e30/learner-baseline &&
  git branch "$E30_MAIN" training/e30/learner-baseline &&
  git switch -c "$E30_FEATURE" "$E30_DEVELOP"
```

### Cherry-pick the change

`-x` includes the partner commit’s identity in the new commit. Compare the complete result with `develop` before generating any release files.

```bash
git cherry-pick -x training/e30/world-entry-limit &&
  git --no-pager log -1 &&
  git --no-pager diff "$E30_DEVELOP"...HEAD
```

## 3. Review and promote the release {#patch}

<div id="promote-a-patch-through-release-to-tagged-main" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="native-minor-source-and-boundaries" class="chapter-anchor-alias" aria-hidden="true"></div>

### Stage and verify the committed source

The receiving feature name has no slash so the pinned SQLcl client can stage it directly. Stage your committed source against your local develop baseline.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project stage -branch-name $E30_DEVELOP
project verify -compared-branch-name $E30_DEVELOP -verbose
exit
SQL
```

Continue when PROJECT reports zero verification errors. Open `dist/releases/next/changes/<your-feature-branch>/stage.changelog.xml` and confirm `tables/world_name_policy.sql` precedes `triggers/world_entries_guard.sql`. The trigger references the policy table.

### Freeze the 1.3.1 candidate

Record the staged distribution as native release 1.3.1. Commit the generated files on your feature branch so the same distribution travels through all three PRs.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project release -version 1.3.1
exit
SQL
```

```bash
test -f dist/releases/1.3.1/release.changelog.xml &&
  git add -- .dbtools/project.config.json dist/releases &&
  git commit -m "build: freeze World name-limit release 1.3.1"
```

### Push your practice bases

Publish the three bases before opening the feature PR.

```bash
git push --atomic origin "$E30_DEVELOP" "$E30_RELEASE" "$E30_MAIN"
```

### Push your feature

```bash
git push -u origin "$E30_FEATURE"
```

### Open the receiving PR

Link the original partner PR so reviewers can compare the source, the received diff and the staged release.

```bash
E30_FEATURE_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base "$E30_DEVELOP" --head "$E30_FEATURE" \
  --title "Receive the partner World-name limit ($E30_SUFFIX)" \
  --body "Partner source: $E30_SOURCE_PR. Review the table, package body and frozen release.") &&
  gh pr view "$E30_FEATURE_PR" --web
```

In **Files changed**, review the two source objects and the generated change order. The table and trigger are under `src/database/e29_author`. Compare them with the [verified receiving PR](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/13/changes).

Wait for the receiving check on your PR and merge the reviewed candidate with a merge commit. If GitHub is still scheduling the check, refresh the PR and rerun the block when the check appears.

```bash
gh pr checks "$E30_FEATURE_PR" --watch &&
  gh pr merge "$E30_FEATURE_PR" --merge
```

::: {.vscode}

![Completed protected replay showing the feature PR merged to develop and the next promotion PR.](name-limit-vscode-hosted-prs.png){style="--preview-width: 100%"}

:::

### Promote develop to release

The release PR takes your merged develop tree to your release branch. Open the PR, confirm both suffixes, and wait for its own receiving check.

```bash
E30_RELEASE_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base "$E30_RELEASE" --head "$E30_DEVELOP" --title "Promote the 1.3.1 candidate ($E30_SUFFIX)" \
  --body "Receiving review: $E30_FEATURE_PR.") &&
  gh pr view "$E30_RELEASE_PR" --web
```

```bash
gh pr checks "$E30_RELEASE_PR" --watch &&
  gh pr merge "$E30_RELEASE_PR" --merge
```

### Promote release to main

Review the release-to-main PR and merge after its own receiving check passes.

```bash
E30_MAIN_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base "$E30_MAIN" --head "$E30_RELEASE" --title "Deliver the World name-limit release ($E30_SUFFIX)" \
  --body "Checked release candidate: $E30_RELEASE_PR.") &&
  gh pr view "$E30_MAIN_PR" --web
```

```bash
gh pr checks "$E30_MAIN_PR" --watch &&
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

The packaging block below finds the release-to-main PR that produced your current main commit and creates the practice tag if it is missing. If your main branch is still at the baseline, finish [Promote release to main](#promote-release-to-main) first.

### Generate the native ZIP from the tag

Run this in the receiver’s Bash terminal. The block verifies that your practice main on GitHub points to the PR merge commit, creates or verifies your local tag, and packages that revision with SQLcl. Continue when SQLcl reports `Your artifact has been generated e30-name-limit-1.3.1.zip`.

```bash
git fetch origin "$E30_MAIN" &&
  E30_MAIN_SHA=$(git rev-parse FETCH_HEAD) &&
  E30_MAIN_PR=$(gh pr list --repo "$E30_RECEIVER" --state merged \
    --base "$E30_MAIN" --head "$E30_RELEASE" --limit 100 --json url,mergeCommit \
    --jq ".[] | select(.mergeCommit.oid == \"$E30_MAIN_SHA\") | .url") &&
  { test -n "$E30_MAIN_PR" || {
    printf 'Your current main commit needs a merged release-to-main PR. Finish Promote release to main first.\n' >&2
    false
  }; } &&
  { if git show-ref --verify --quiet "refs/tags/$E30_TAG"; then
      test "$(git rev-parse "refs/tags/$E30_TAG^{commit}")" = "$E30_MAIN_SHA" || {
        printf 'The local practice tag points to a different commit.\n' >&2
        false
      }
    else
      git tag -a "$E30_TAG" "$E30_MAIN_SHA" -m "World name-limit training release"
    fi
  } &&
  git switch --detach "refs/tags/$E30_TAG" &&
  e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project gen-artifact -name e30-name-limit -version 1.3.1 -format zip
exit
SQL
```

### Deploy to the baseline app

Check that the E.29 initialization and baseline installation are complete. This uses the same mapping and saved connection, and installs the ZIP built from your merged PR. Look for `Liquibase: Update has been successful`.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/e30-name-limit-1.3.1.zip
exit
SQL
```

### Confirm the greeting and the new limit

Reload [the same APEX app](http://127.0.0.1:8080/ords/f?p=829003:1). If prompted, sign in as `LAB_USER` with the password you used for the baseline. On the prepared lab Mac, run this in a private Bash terminal to display it.

```bash
cat "$HOME/projects/APEX_CICD/.local-apex/e1-secrets.json" |
  python3 -c 'import json, sys; print(json.load(sys.stdin)["LAB_USER"])'
```

If you set the password during E.29 lab initialization or received it from your lab operator, use that password.

Select **Create greeting** with the default entries, then open **Greeting history** from the navigation menu and check the latest row. If the menu is collapsed, open the navigation menu first. The original row remains below the new one. Greeting IDs vary by run.

![Greeting history after deployment. The new Hello World row belongs to the lab user and the original row remains below it.](name-limit-greeting-history.png){style="--preview-width: 100%"}

### See the rejection in World entries

Run this in the receiver’s Bash terminal against your exercise app. It inserts and commits a five-character policy override so the browser session can see it. If an override already exists, the insert fails and leaves it in place.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
insert into world_name_policy (policy_id, name_limit) values (1, 5);
commit;
exit
SQL
```

1. In APEX, open **World entries** and select **Create**.
2. Enter `World!` in **Entry Text**, enter `Y` in **Active**, then select **Create** in the form. Look for **World name exceeds the configured character limit**. The form stays open.
3. Replace the text with `World` and select **Create** again. The form closes and the entry appears in the list. The Home page uses saved entries in its dropdown.

![The World entry form keeps World! open and shows ORA-20305 above the Create button.](world-entry-rejected.png){style="--preview-width: 100%"}

Restore the default before continuing. This deletes the five-character override created by the demo and leaves the saved World entry in place.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
delete from world_name_policy where policy_id = 1 and name_limit = 5;
commit;
exit
SQL
```

### Verify the boundary and the configurable limit

The verification SQL checks the same trigger through inserts and an update. With the default limit, an 80-character entry saves and an 81-character entry raises `-20305`. Under a temporary limit of five, `World` saves, and both creating `World!` and renaming `World` to `World!` are refused. The script rolls back its entries and override, and checks that greeting history is unchanged.

<details>
<summary>View the complete verification SQL</summary>

```sql
set serveroutput on
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback

declare
    baseline_id greeting_history.greeting_id%type;
    entry_id_to_check world_entries.entry_id%type;
    saved_name world_entries.entry_text%type;
    entry_count number;
    history_count number;
    matches number;
begin
    select count(*) into matches from world_name_policy;
    if matches <> 0 then
        raise_application_error(-20430, 'Restore the default World limit before running this check');
    end if;

    select min(greeting_id), count(*) into baseline_id, history_count
      from greeting_history;
    if baseline_id is null then
        raise_application_error(-20431, 'The baseline greeting is missing');
    end if;
    select count(*) into entry_count from world_entries;
    savepoint before_entry_checks;

    insert into world_entries (entry_text) values (rpad('A', 80, 'A'))
        returning entry_id into entry_id_to_check;
    select entry_text into saved_name from world_entries where entry_id = entry_id_to_check;
    if saved_name <> rpad('A', 80, 'A') then
        raise_application_error(-20432, 'The accepted 80-character World name changed');
    end if;

    begin
        insert into world_entries (entry_text) values (rpad('B', 81, 'B'));
        raise_application_error(-20433, 'The 81-character World name was accepted');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;

    insert into world_name_policy (policy_id, name_limit) values (1, 5);
    insert into world_entries (entry_text) values ('World')
        returning entry_id into entry_id_to_check;
    begin
        insert into world_entries (entry_text) values ('World!');
        raise_application_error(-20436, 'The five-character override accepted World!');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;
    begin
        update world_entries set entry_text = 'World!' where entry_id = entry_id_to_check;
        raise_application_error(-20437, 'The five-character override accepted a rename to World!');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;
    select entry_text into saved_name from world_entries where entry_id = entry_id_to_check;
    if saved_name <> 'World' then
        raise_application_error(-20438, 'The refused rename changed World');
    end if;

    rollback to before_entry_checks;
    select count(*) into matches from world_entries;
    if matches <> entry_count then
        raise_application_error(-20435, 'The verification left World entries behind');
    end if;
    select count(*) into matches from greeting_history;
    if matches <> history_count then
        raise_application_error(-20439, 'The verification changed greeting history');
    end if;
    dbms_output.put_line('E30_NAME_LIMIT_PASS: 80 saved, 81 refused, World saved, World! refused, changes rolled back');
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
E30_NAME_LIMIT_PASS: 80 saved, 81 refused, World saved, World! refused, changes rolled back
```

## 5. Return the released history to develop {#return-the-released-state-before-the-next-native-feature}

Create and review a return PR from your practice main to your practice develop. It brings back the released merge history even if the source tree already matches.

```bash
E30_RETURN_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base "$E30_DEVELOP" --head "$E30_MAIN" --title "Return the 1.3.1 release ($E30_SUFFIX)" \
  --body "Delivered through $E30_MAIN_PR with local tag $E30_TAG.") &&
  gh pr view "$E30_RETURN_PR" --web
```

```bash
gh pr checks "$E30_RETURN_PR" --watch &&
  gh pr merge "$E30_RETURN_PR" --merge &&
  git fetch origin &&
  git merge-base --is-ancestor "$E30_TAG" "origin/$E30_DEVELOP" &&
  printf 'Released tag %s is in %s.\n' "$E30_TAG" "$E30_DEVELOP"
```

E.30 is complete when the app saves a normal greeting, World entries shows the expected acceptance and rejection, the verification SQL passes, and the released tag is an ancestor of your develop branch.

## Cleanup {#cleanup}

<div id="cleanup-and-the-retained-handover" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="cleanup-remove-this-tutorials-training-targets" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="run-target-cleanup" class="chapter-anchor-alias" aria-hidden="true"></div>

Close the app and use E.29’s cleanup chapter to remove this run’s app and schema with the original database settings. If you choose to remove the exercise folder, that also removes the receiving clone. Your practice PRs remain available for review on GitHub.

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

![Completed protected replay showing the four PRs, return ancestry and scoped target cleanup.](name-limit-vscode-return.png){style="--preview-width: 100%"}

:::

[Historical E.30 maintainer replay and evidence](sprint_E.30_increment_demo.md#complete-shared-operating-journey)

<footer id="version-history"><a href="https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.30/sprint_E.30_version_history.md#version-history">2.2.0</a></footer>
