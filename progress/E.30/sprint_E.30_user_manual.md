# Partner branches and releases {#partner-branches-receiving-reviews-and-native-releases}

You maintain the receiving team’s Hello/World app. A partner adds an 80-character World-name limit. The change adds a `WORLD_NAME_POLICY` table and updates the `WORLD_ENTRIES_GUARD` trigger to check a name when it is saved in **World entries**. You will receive both changes in one feature PR, promote the checked release, and confirm the limit in the same app where you installed the baseline.

1. Install the same 1.1.4 baseline used in E.29 and confirm it in APEX.
2. Cherry-pick the partner’s table and PL/SQL change into a receiving feature branch.
3. Merge the checked feature PR into `develop`, then promote the source to `release`. Build the native ZIP there and submit the release files and checksum to `main` for review.
4. Tag the approved `main` commit and deploy the same 1.3.1 ZIP built on `release`, then use **World entries** to see `World` save and `World!` be rejected under a five-character demo limit. The verification SQL also checks the default 80-character boundary and preserves the original greeting.

## From partner change to running app {#reviewed-release-path}

<div id="model" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="understand-the-git-and-github-features-in-this-lesson" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="recover-from-the-observed-failures" class="chapter-anchor-alias" aria-hidden="true"></div>

<ol class="branch-flow" aria-label="Branch promotion">
  <li><strong>Feature</strong><span>Cherry-pick the partner change.</span></li>
  <li><strong>Develop</strong><span>Merge the checked feature PR.</span></li>
  <li><strong>Release</strong><span>Freeze the files and build the ZIP.</span></li>
  <li><strong>Main</strong><span>Merge the release PR, then tag the approved revision.</span></li>
</ol>

The receiver is [APEX_CICD_E.30_Name_Limit_Replay](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay). The partner is [APEX_CICD_E.30_Name_Limit_Partner](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Partner). The partner’s [source pull request](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Partner/pull/2) contains the policy table and World entries trigger.

As in E.29, use branches with a suffix from your exercise folder. E.30 has a feature branch and three practice bases for `develop`, `release`, and `main`. The three bases start at the same 1.1.4 source. Your feature PR brings the change into your develop branch, the next PR promotes it to `release`, and the final PR delivers the source and build records to `main`, and the return PR brings the released history back to your develop branch.

Build and freeze the deployable ZIP on your `release` branch. After the branch is created at baseline, GitHub accepts updates to `main` only through a PR. The approved `main` commit records what was delivered.

::: {.cli}

[Previous lesson · E.29 APEX page transfer and migration (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli)

:::

::: {.vscode}

[Previous lesson · E.29 APEX page transfer and migration (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode)

:::

## 1. Prepare the lab and install the baseline {#baseline}

<div id="prepare-one-isolated-training-workspace" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="acquire-the-actual-repositories-and-inspect-the-baseline" class="chapter-anchor-alias" aria-hidden="true"></div>

E.29 transferred a page in the Hello/World app. Here you’ll receive a World-name rule and promote it through develop, release and main. Start in a new Bash terminal with the tools and Oracle/APEX lab from the [Foundation prerequisites](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/). E.30 supplies its own exercise folder and app. It installs the same 1.1.4 baseline used in E.29.

### Select the lab and tools

The defaults below use the local Podman lab. For a separate training PDB, set the route to `operator` and use the Oracle service and ORDS base URL from your lab operator. If you installed the pinned tools in a custom checkout, set `E29_PREPARED_TOOLS` to that checkout’s tools folder before running the block.

```bash
export E30_DB_ROUTE=local-podman
export E29_DB_CONNECT="//127.0.0.1:1521/FREEPDB1"
export E29_ORDS_URL="http://127.0.0.1:8080/ords/"

for tools in "${E29_PREPARED_TOOLS:-$HOME/apex-cicd-training-progress/.local-apex/tools}" \
  "$HOME"/apex-cicd-training-rebuild.*/.local-apex/tools; do
  if [[ -x $tools/jdk-21.0.12.1+1/Contents/Home/bin/java &&
        -x $tools/sqlcl-25.4.1.022.0618/sqlcl/bin/sql ]]; then
    export JAVA_HOME="$tools/jdk-21.0.12.1+1/Contents/Home"
    export PATH="$JAVA_HOME/bin:$tools/sqlcl-25.4.1.022.0618/sqlcl/bin:$PATH"
    break
  fi
done
```

### Clone the receiver {#clone-your-receiver}

To continue an exercise in a new terminal, [reopen its receiver](#reopen-owning-exercise). To start again, clone a fresh receiver below. The local lab can [restart from the baseline](#restart-the-local-lab) even if the previous exercise folder is gone.

The checkout contains the current exercise’s setup and native project. Its baseline tag identifies the starting tree for your PRs.

```bash
E30_RECEIVER=rstyczynski/APEX_CICD_E.30_Name_Limit_Replay
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e30-lesson.XXXXXX") &&
  git clone --branch training/e30/standalone-baseline-v4 \
    "https://github.com/$E30_RECEIVER.git" "$E29_WORK/receiver" &&
  cd "$E29_WORK/receiver" &&
  printf 'Exercise folder: %s\n' "$E29_WORK"
```

::: {.vscode}

Use a Bash terminal in your Foundation training window. To open the receiver in its own VS Code window, run this from the checkout.

```bash
code --new-window .
```

:::

### Prepare the E.30 database target

<div id="copy-the-local-sys-password" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="run-provisioning" class="chapter-anchor-alias" aria-hidden="true"></div>

The tool check verifies Java, SQLcl and your GitHub CLI sign-in. On the local Podman lab, setup reads `ORACLE_PASSWORD` from the newest dated `~/.config/apex-cicd-training-*-*/platform.env`. If no dated state file exists, it uses the standard `~/.config/apex-cicd-training/platform.env`. The local route supplies the password directly to provisioning. For a separate training PDB, enter the SYS password from your lab operator at the hidden prompt.

Setup checks APEX and ORDS, creates `E30_LEARNER`, reserves app `830016`, and saves the exercise’s SQLcl connection. It reuses the shared training workspace when it already exists. If setup asks for a new `LAB_USER` password, save it for the browser step.

<details>
<summary>Resume a local run paused at the older SYS prompt</summary>

Press **Ctrl+C** at the prompt. In the existing receiver checkout, select the updated starting tag and run provisioning below.

```bash
git fetch origin tag training/e30/standalone-baseline-v4 &&
  git switch --detach training/e30/standalone-baseline-v4
```

</details>

<details>
<summary>View the provisioning SQL</summary>

```sql
whenever oserror exit failure rollback
whenever sqlerror exit failure rollback
set echo off verify off define off
alter session set container=FREEPDB1;
set serveroutput on

declare
  matches number;
begin
  select count(*) into matches from apex_workspaces where workspace = 'E1_DEV_C';
  if matches <> 0 then raise_application_error(-20430, 'E1_DEV_C already exists'); end if;
  select count(*) into matches from dba_users where username = 'APEX_TRAINING_OWNER';
  if matches <> 0 then raise_application_error(-20431, 'Training workspace owner already exists'); end if;
end;
/

create user APEX_TRAINING_OWNER no authentication;
begin
  apex_instance_admin.add_workspace(p_workspace => 'E1_DEV_C',
                                    p_primary_schema => 'APEX_TRAINING_OWNER');
  apex_util.set_security_group_id(apex_util.find_security_group_id('E1_DEV_C'));
  apex_util.create_user(p_user_name => 'LAB_USER',
                        p_web_password => '__LAB_PASSWORD__',
                        p_developer_privs => null,
                        p_default_schema => 'APEX_TRAINING_OWNER',
                        p_change_password_on_first_use => 'N');
  commit;
  if apex_util.is_username_unique('LAB_USER') then
    raise_application_error(-20432, 'Training browser user is missing');
  end if;
end;
/
prompt APEX_TRAINING_WORKSPACE_READY
exit success
```

```sql
set echo off verify off heading off feedback off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
alter session set container=FREEPDB1;

declare
  matches number;
begin
  if not (('&e29_schema' = 'E29_QUALIFIED' and &e29_app = 829003)
       or ('&e29_schema' = 'E29_VISUAL' and &e29_app = 829004)
       or ('&e29_schema' = 'E30_LEARNER' and &e29_app = 830016)) then
    raise_application_error(-20404, 'Select a supported training schema and app ID pair');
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
E29_SQL_HOME="$E29_WORK/private/sqlcl"
E29_MAPPING="$PWD/sprint-work/E.30/learner-mapping.properties"

bash sprint-work/E.29/check-tools.sh &&
  source sprint-work/E.29/checks.sh &&
  python3 sprint-work/E.30/training_target.py prepare "$E29_WORK"
```

Continue when you see `Saved SQLcl connection e29_target for E30_LEARNER.` Setup prints the browser URL for your lab.

### Restart the local lab {#restart-the-local-lab}

If the local setup reports that the E.30 target already exists and you want to restart from Chapter 1, use the fresh receiver you just cloned. Each local Podman database has one E.30 target. This action removes the old E.30 app and schema, including its greeting data, and creates a fresh target and SQLcl connection. The shared workspace and `LAB_USER` remain available. On a separately managed training PDB, use the original receiver to resume or ask the operator for an available target.

<details>
<summary>View the restart SQL</summary>

The restart preflight checks APEX and the tablespace. The [cleanup SQL](#cleanup) verifies the app and schema association before removing the target. The provisioning SQL above then creates the replacement.

```sql
declare
  matches number;
begin
  select count(*) into matches from apex_release where version_no like '24.2.%';
  if matches <> 1 then raise_application_error(-20441, 'Expected APEX 24.2'); end if;
  select count(*) into matches from dba_tablespaces where tablespace_name = 'USERS';
  if matches <> 1 then raise_application_error(-20443, 'Expected the USERS tablespace'); end if;
end;
/
```

</details>

```bash
E29_WORK=$(cd .. && pwd -P)
E29_SQL_HOME="$E29_WORK/private/sqlcl"
E29_MAPPING="$PWD/sprint-work/E.30/learner-mapping.properties"

bash sprint-work/E.29/check-tools.sh &&
  source sprint-work/E.29/checks.sh &&
  python3 sprint-work/E.30/training_target.py restart-local "$E29_WORK"
```

When the connection is saved, continue with **Install and confirm the 1.1.4 baseline**.

<div id="reopen-owning-exercise" class="chapter-anchor-alias" aria-hidden="true"></div>

<details>
<summary>Continue an existing exercise in a new terminal</summary>

Open the same receiver in Bash, run **Select the database** with the same settings, then restore the exercise paths and checks. Continue at the step you reached. If you already froze release files on the feature branch, finish that run with the [2.3.2 workflow](https://github.com/rstyczynski/APEX_CICD/blob/f7f13a1/progress/E.30/sprint_E.30_user_manual.md#patch).

```bash
E29_WORK=$(cd .. && pwd -P)
E29_SQL_HOME="$E29_WORK/private/sqlcl"
E29_MAPPING="$PWD/sprint-work/E.30/learner-mapping.properties"
bash sprint-work/E.29/check-tools.sh &&
  source sprint-work/E.29/checks.sh
```

If SQLcl reports **Unknown connection e29_target**, check the receiver and its SQLcl profile path. If the receiver or saved connection is gone, use the local restart step above to start again from the baseline.

</details>

### Install and confirm the 1.1.4 baseline

Download the original E.29 baseline ZIP. SQLcl installs it in the E.30 app using the local project metadata and the E.30 mapping. A fresh install applies 36 changesets.

```bash
{ test -s "$E29_WORK/private/E30_LEARNER.owned" || {
    printf 'Prepare this E.30 target or reopen the owning exercise before installing the baseline.\n' >&2
    false
  }; } &&
  gh release download training-bug69-legacy \
    --repo rstyczynski/APEX_CICD_E.29_Foundation_2x \
    --pattern e29-baseline-bug69-1.1.4.zip --dir artifact --skip-existing &&
  e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/e29-baseline-bug69-1.1.4.zip
exit
SQL
```

Open [the local E.30 app](http://127.0.0.1:8080/ords/f?p=830016:1), or use the URL printed by setup for your training PDB. Sign in as `LAB_USER` with the password you set during provisioning or received from your lab operator. Confirm that Home shows **Create greeting** and **Greeting history** contains **Hello World**.

## 2. Receive the partner’s name-limit change {#partner}

<div id="inspect-the-original-feature-and-the-refusalrevalidation-loop" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="map-partner-tags" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="follow-both-linked-transfers-and-their-selected-order" class="chapter-anchor-alias" aria-hidden="true"></div>

Use the E.30 Bash terminal in the receiver. In VS Code, use the Source Control view to inspect the two SQL files after the cherry-pick.

### Add the partner remote

```bash
E30_PARTNER=rstyczynski/APEX_CICD_E.30_Name_Limit_Partner
E30_SOURCE_PR="https://github.com/$E30_PARTNER/pull/2"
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
  git branch "$E30_DEVELOP" training/e30/standalone-baseline-v4 &&
  git branch "$E30_RELEASE" training/e30/standalone-baseline-v4 &&
  git branch "$E30_MAIN" training/e30/standalone-baseline-v4 &&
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

### Push your practice bases

Publish the three baseline branches before opening the feature PR. This creates your practice main branch. Later updates go through the release-to-main PR.

```bash
git push --atomic origin "$E30_DEVELOP" "$E30_RELEASE" "$E30_MAIN"
```

### Push your feature

```bash
git push -u origin "$E30_FEATURE"
```

### Open the receiving PR

Link the original partner PR so reviewers can compare the source with the received diff and the native receiving check.

```bash
E30_FEATURE_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base "$E30_DEVELOP" --head "$E30_FEATURE" \
  --title "Receive the partner World-name limit ($E30_SUFFIX)" \
  --body "Partner source: $E30_SOURCE_PR. Review the policy table and World entries trigger.") &&
  gh pr view "$E30_FEATURE_PR" --web
```

In **Files changed**, review the two source objects. The table and trigger are under `src/database/e29_author`. Compare them with the [verified receiving PR](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/16/changes).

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

### Open the release branch locally

After the develop-to-release PR merges, switch to your release branch and fast-forward to the reviewed source.

```bash
git switch "$E30_RELEASE" &&
  git pull --ff-only origin "$E30_RELEASE"
```

### Stage and verify the committed source

Run SQLcl on your practice release branch. Compare its promoted source with your local practice main, which is still at the original baseline so the generated distribution covers the complete release.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project stage -branch-name $E30_MAIN
project verify -compared-branch-name $E30_MAIN -verbose
exit
SQL
```

Continue when PROJECT reports zero verification errors. Open `dist/releases/next/changes/<your-release-branch>/stage.changelog.xml` and confirm `tables/world_name_policy.sql` precedes `triggers/world_entries_guard.sql`. The trigger references the policy table.

### Freeze the 1.3.1 candidate

Freeze the staged distribution on `release`. The command writes the native release metadata and changelogs. Commit those generated files before packaging.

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

### Generate the native ZIP on release

<div id="generate-the-native-zip-from-the-tag" class="chapter-anchor-alias" aria-hidden="true"></div>

Generate the deployable ZIP once from the frozen release branch. Continue when SQLcl reports `Your artifact has been generated e30-name-limit-1.3.1.zip`.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project gen-artifact -name e30-name-limit -version 1.3.1 -format zip
exit
SQL
```

Record the ZIP’s SHA-256 outside the native distribution. The PR will include the checksum and generated release files. Keep the ZIP in the receiver’s local `artifact` directory for deployment.

```bash
E30_ZIP=artifact/e30-name-limit-1.3.1.zip
E30_CHECKSUM=support/e30-name-limit-1.3.1.sha256

test -s "$E30_ZIP" &&
  openssl dgst -sha256 -r "$E30_ZIP" > "$E30_CHECKSUM" &&
  git add -- "$E30_CHECKSUM" &&
  git commit -m "build: record the World name-limit ZIP checksum" &&
  git push origin "$E30_RELEASE"
```

### Promote release to main

> **Protected `main`.** After the branch is created at the baseline, merging a pull request is the only way to update `main` or a practice `main-e30-*` branch. In E.30, open that PR from `release` and merge after `receiving-native` passes.

Review the native release files and ZIP checksum alongside the source in **Files changed**.

```bash
E30_MAIN_PR=$(gh pr create --repo "$E30_RECEIVER" \
  --base "$E30_MAIN" --head "$E30_RELEASE" --title "Deliver the World name-limit release ($E30_SUFFIX)" \
  --body "Checked release candidate: $E30_RELEASE_PR. Review dist/releases/1.3.1 and $E30_CHECKSUM.") &&
  gh pr view "$E30_MAIN_PR" --web
```

```bash
gh pr checks "$E30_MAIN_PR" --watch &&
  gh pr merge "$E30_MAIN_PR" --merge
```

## 4. Tag, deploy and confirm the change {#deployment}

<div id="observe-the-actual-application-and-saved-greeting" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="validate-the-native-minor-candidate" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="minor" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="native-deployment-mappings-and-sql" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="native-deployment-mapping-and-package-identity" class="chapter-anchor-alias" aria-hidden="true"></div>
<div id="native-patch-source-and-observed-deployment" class="chapter-anchor-alias" aria-hidden="true"></div>

### Tag the reviewed main commit

Confirm that the merged main tree matches the reviewed release tree, then tag the approved main commit. You’ll deploy the ZIP you already built on release.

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
  E30_APPROVED_RELEASE=$(gh pr view "$E30_MAIN_PR" --json headRefOid --jq .headRefOid) &&
  git diff --exit-code "$E30_APPROVED_RELEASE" "$E30_MAIN_SHA" &&
  { if git show-ref --verify --quiet "refs/tags/$E30_TAG"; then
      test "$(git rev-parse "refs/tags/$E30_TAG^{commit}")" = "$E30_MAIN_SHA" || {
        printf 'The local practice tag points to a different commit.\n' >&2
        false
      }
    else
      git tag -a "$E30_TAG" "$E30_MAIN_SHA" -m "World name-limit training release"
    fi
  } &&
  git switch --detach "refs/tags/$E30_TAG"
```

### Deploy to the baseline app

Check that you installed the baseline in Chapter 1. Verify the local ZIP against the checksum reviewed on main. SQLcl then installs those same bytes using the E.30 mapping and saved connection. Look for `Liquibase: Update has been successful`.

```bash
{ test "$(git rev-parse HEAD)" = "$(git rev-parse --verify "refs/tags/$E30_TAG^{commit}" 2>/dev/null)" || {
    printf 'Check out your approved main tag before deploying.\n' >&2
    false
  }; } &&
  { openssl dgst -sha256 -r "$E30_ZIP" | cmp -s - "$E30_CHECKSUM" || {
    printf 'The release ZIP is missing or differs from the approved checksum.\n' >&2
    false
  }; } &&
  e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file "$E30_ZIP"
exit
SQL
```

### Confirm the greeting and the new limit

Reload [the same APEX app](http://127.0.0.1:8080/ords/f?p=830016:1). If prompted, sign in as `LAB_USER` with the password you used for the baseline. On the prepared lab Mac, run this in a private Bash terminal to display it.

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

<div id="get-the-e30-verification-sql" class="chapter-anchor-alias" aria-hidden="true"></div>

Run this block in the receiver’s Bash terminal after removing the demo override. The verification SQL checks the same trigger through inserts and an update. With the default limit, an 80-character entry saves and an 81-character entry raises `-20305`. Under a temporary limit of five, `World` saves, and both creating `World!` and renaming `World` to `World!` are refused. The script rolls back its entries and override, and checks that greeting history is unchanged.

```bash
e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<'SQL'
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
SQL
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

Close the app. In the receiver’s Bash terminal, use the Oracle service and ORDS URL from Chapter 1. The cleanup command verifies the recorded PDB and schema ownership, then removes the E.30 app and schema. On local Podman, cleanup uses the same database build credential as setup. For a separate training PDB, enter the SYS password at the hidden prompt. Keep the exercise folder and PRs if you want to review the run.

<details>
<summary>View the cleanup SQL</summary>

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
       or (target_schema='E30_MIGRATION' and target_app=830002)
       or (target_schema='E30_LEARNER' and target_app=830016)) then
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

</details>

```bash
python3 sprint-work/E.30/training_target.py remove "$E29_WORK"
```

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

<footer id="version-history"><a href="https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.30/sprint_E.30_version_history.md#version-history">2.4.3</a></footer>
