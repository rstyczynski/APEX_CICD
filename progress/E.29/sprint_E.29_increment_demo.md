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


Bring a Hello/World Home page update from the 2.x partner into the 1.x receiver.

1. **Install the baseline.** On a fresh target, deploy the prebuilt **1.1.4 ZIP**. Sign in as `LAB_USER` and confirm your app shows **Create greeting**. If the baseline is already installed on your exercise target, go straight to the browser check.
2. **Receive the change.** Fetch and cherry-pick the partner’s commit, stage and verify its distribution with SQLcl, then commit the generated files before opening your practice PR.
3. **Build and deploy the update.** Use SQLcl PROJECT to release and package the merged, reviewed distribution as **1.2.1**. Deploy that ZIP to the same app and confirm it now shows **Save partner greeting**.

Choose CLI or VS Code with the mode switch and start at Chapter 1.

## From partner pull request to running app {#reviewed-release-path}

A **pull request (PR)** proposes merging changes from a **head branch** into a **base branch**. In both modes, you cherry-pick the 2.x Home page change into the 1.x receiver, publish two branches for your run, then open and review your own PR. The head holds your cherry-pick and the matching SQLcl-generated distribution. The base starts at the partner’s 1.1.4 baseline tag and receives the change when you merge. This follows the [E.28 receiving PR exercise](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/).

![E.29 branching diagram. Fetch the baseline and Home page tags from the partner. The 1.1.4 baseline ZIP is an asset on the partner’s GitHub Release. Stage and commit the distribution before pushing the PR head. Review the source and distribution, wait for the native check, and merge the PR. Release and package 1.2.1 from that merged distribution.](receiving-pr-workflow.png)

A **Git tag** names a specific commit. We use **GitHub Releases** to share deployment ZIPs as assets attached to a tagged release. In E.29, you download the partner’s prebuilt 1.1.4 baseline asset. You build 1.2.1 from your own PR merge and deploy it locally. A GitHub Release can also host that ZIP if you need to share it.

If you removed the local Podman database, start with [Rebuild the local Podman lab](#rebuild-the-local-podman-lab).

## 1. Prepare the lab and install the baseline {#prepare-the-exact-application-and-toolchain}

The receiver is [APEX_CICD_E.29](https://github.com/rstyczynski/APEX_CICD_E.29); the partner is [APEX_CICD_E.29_Foundation_2x](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x). Both are public synthetic training repositories. Progress stays in APEX_CICD. The E.28 handoff uses the merged [1.x receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.28/pull/1) and [2.x source PR #2](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/2). The new native source derives from the actual root app/schema, rather than relabeling E.28's plain SQL fixture as a deployed APEX app.

Native replay uses the local Oracle 23.26.3/APEX 24.2 host, Java 21 and qualified SQLcl **25.4.1.0, build 25.4.1.022.0618**. The selected Git state's `.dbtools/project.config.json` must agree with the executing release. Read the actual release/build before every native operation. A newer executable or manually edited version field does not qualify it. [Oracle PROJECT documentation](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/project.html) defines native export, stage, verify, release, packaging and deployment. Use slashless staging branches because this pinned client has an observed slash-path verification defect.

Use the [local Podman lab](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup) or your own disposable Oracle PDB with APEX 24.2, a `USERS` tablespace, and ORDS serving the same PDB. Chapter 1 assigns each exercise folder its own schema and app ID. The baseline ZIP installs the app and its lab data into that target.

### Rebuild the local Podman lab

Complete the [shared macOS tool setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#macos-tools), then the [local lab installation](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup). Keep the setup checkouts at the paths you chose there. E.32 supplies tool selection and read-only readiness; E.31 supplies the Oracle/APEX/ORDS stack and private instance record. Tool setup alone does not install a database. The E.32 setup snapshot is private: accept the owner's invitation and configure GitHub HTTPS authentication before cloning it.

For this lesson select the **default** Foundation stack: Podman connection `apex-cicd`, database port **1521**, HTTP port **8080**, Oracle **23.26.3**, APEX **24.2** and ORDS **25.3**. E.29's local helper uses `apex-db` on this connection. The installer also supports other stack names and APEX 26.1, but those are separate selections; this lesson's local route requires the default APEX 24.2 stack.

Initialization creates an absent stack. If selected resources already exist, including a partial installation, it reports `STACK_EXISTS` and leaves them unchanged. Inspect the result and follow the shared prerequisites' verification/recovery instructions. Use `--replace` only when intentionally discarding that stack's data; replacement also discards existing lesson apps and saved connections must be recreated. Other stacks remain. A running container or cached instance page alone does not establish readiness.

Generated passwords belong in `~/.config/apex-cicd/passwords.json` (or your explicitly selected private home cache), and tool selections in `~/.config/apex-cicd/foundation.json`. Keep both outside checkout scratch. The instance guide provides endpoint and password retrieval hints without publishing values. Do not copy the former `.local-apex/e1-secrets.json` record to a fresh setup. An older prepared lab without an E.31 instance record must use the operator-supplied existing-PDB route below, or be deliberately replaced through the installer; a missing readiness record is not a reason to reset it automatically.

The [E.31 installer reference](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.31/sprint_E.31_user_manual.md) owns stack lifecycle and recovery. The [E.32 tools and readiness reference](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.32/sprint_E.32_user_manual.md) owns tool configuration and reports. Continue below once your chosen APEX 24.2 lab is running.

### Get the progress checkout

To resume a run, [reopen its exercise folder](#reopen-owning-exercise). For a fresh run, create a new folder below. Setup will allocate a separate app and schema on the same PDB.

On macOS, follow the [Foundation installation steps](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#macos-tools) for Git, GitHub CLI, Python, and the pinned Java and SQLcl builds. Open Bash and use Git to get the progress checkout.

The progress repository supplies the SQL and validation helpers. The two Foundation repositories supply the application sources. This edition reuses the fixed `training/e29/walkthrough-v3.3.0` setup helpers; the corrected SQLcl sequence is shown below. The sparse checkout retrieves the operating files without the archived chat. For the pull request exercise, sign in with a GitHub account that has write access to the E.29 receiver. Choose a new exercise folder for each replay.

Run this block from **any directory, including `~`**, in a new Bash terminal. It clones the fixed helper snapshot before asking Git for the checkout root. The local HTML and GitHub Pages editions use this same block.

```bash
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-lesson.XXXXXX") &&
git clone --depth 1 --filter=blob:none --sparse \
  --branch training/e29/walkthrough-v3.3.0 \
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

Run the setup below in that terminal. The printed path confirms that you’re in the progress checkout.

```bash
cd "$(git rev-parse --show-toplevel)" &&
test -f progress/E.29/tests/create-training-target.sql &&
E29_PROGRESS=$PWD &&
E29_WORK=$(dirname "$E29_PROGRESS") &&
printf '%s\n' "$E29_PROGRESS"
```

Run the remaining Chapter 1 commands in the Bash terminal you’ll keep open through Chapter 4.

![The actual integrated Bash terminal shows the progress-root check and resulting checkout path.](screenshots/steps/e29-bash-ready.png)

:::

### Initialize the training database {#create-the-migration-schema-and-save-its-sqlcl-connection}

Complete these steps in the Bash terminal you’ll use for the exercise. After initialization, you’ll install the baseline.

#### 1. Set the database and ORDS URLs {#check-the-local-lab}

Run this in your lab’s Bash terminal. Use these values for the local Podman lab, or replace them with the Oracle service and ORDS URL for your own training PDB. Use private loopback forwarding if your PDB is hosted elsewhere.

```bash
export E29_DB_CONNECT="//127.0.0.1:1521/FREEPDB1"
export E29_ORDS_URL="http://127.0.0.1:8080/ords/"
```

Set both values again if you open a new terminal. Initialization prints your app link using this ORDS base URL. [Existing PDB prerequisites](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#existing-oracle-database)

#### 2. Set up Java and SQLcl {#check-the-tools-before-you-start}

The shared prerequisites create `FOUNDATION_CHECKOUT` (normally `$HOME/foundation-setup`). Run the following in that setup checkout to select E.29's checksum-pinned Java and SQLcl builds. Setup installs tools only; it retains its selection outside Git. Latest Homebrew SQLcl and E.30's 25.4.2 build do not match this lesson. An unavailable selection refuses rather than substituting another build.

```bash
FOUNDATION_CHECKOUT="$HOME/foundation-setup"
bash "$FOUNDATION_CHECKOUT/scripts/foundation.sh" setup --tools java,sqlcl \
  --select java=21.0.12.1+1 --select sqlcl=25.4.1.022.0618
```

Use your actual setup path if you chose another directory. The environment command reads the private selection and emits quoted PATH/JAVA_HOME exports without installing anything. Apply it in the Bash terminal used for this lesson, including each new VS Code terminal. Keep this environment for the lesson's tool check and native SQLcl commands.

```bash
FOUNDATION_ENV=$(bash "$FOUNDATION_CHECKOUT/scripts/foundation.sh" env) &&
  eval "$FOUNDATION_ENV"
```

Do not put a prepared-cache PATH block over these selections. Fix a mismatch by selecting the required build and reapplying `env`; never change the project's version field to bypass it.

#### Run initialization {#run-initialization}

Run this in the same Bash terminal to start with an empty target. With the local Podman endpoints, the helper prepares the schema through the running `apex-db` container and uses the existing `E1_DEV_C` workspace and `LAB_USER` from local lab setup.

For your own Oracle PDB, enter the SYS password from your lab operator at the hidden prompt. If your own PDB uses **both** of the sample loopback URLs, first run `export E29_DB_ROUTE=existing` in Bash. If the external workspace is missing, choose and save the new `LAB_USER` password when prompted.

Setup creates an exercise schema in a free app slot and saves the SQLcl connection and deployment mapping for both releases. Rerunning this start step removes the app, schema and lab data owned by this exercise folder before preparing a clean target.

<details>
<summary>View the initialization SQL</summary>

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
       or ('&e29_schema' = 'E29_RUN_' || to_char(&e29_app) and &e29_app between 829100 and 829199)) then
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
select 'E29_OWNER_ID=' || user_id from dba_users where username = '&e29_schema';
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
bash "${E29_PROGRESS:?Complete Get the progress checkout first}/sprint-work/E.29/check-tools.sh" &&
  source "$E29_PROGRESS/progress/E.29/tests/create-training-target.sh"
```

If the tool check fails, resolve the reported item using the [Foundation prerequisites](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/) and rerun the block. Continue when you see `APEX_TRAINING_LAB_READY` and `Saved SQLcl connection e29_target`. If initialization stops after creating a schema, it uses the ownership record to clean up and retry once. If it still stops, use the reported error before rerunning with the same endpoints.

#### Reopen an existing exercise {#reopen-owning-exercise}

> **Returning to the same run?** Reopen its exercise folder and saved connection. To start a new run, create a new exercise folder and let setup allocate its own app and schema.

<details>
<summary>Reopen your existing E.29 exercise</summary>

Replace the example path with the exercise folder printed when you first ran setup. If you have several exercise folders, select the one that contains the saved connection for this PDB.

```bash
E29_WORK="/path/to/earlier/e29-lesson.XXXXXX"
export E29_PROGRESS="$E29_WORK/progress"
export E29_SQL_HOME="$E29_WORK/private/sqlcl"
E29_MAPPING="$E29_WORK/private/e29-mapping.properties"
source "$E29_PROGRESS/sprint-work/E.29/checks.sh"
```

For a run started with E.29 3.2.1 or earlier, use the app link you saved and set `E29_MAPPING="$E29_PROGRESS/progress/E.29/tests/qualified-mapping.properties"`. For a newer run, use the URL in `$E29_WORK/private/e29-app-url`. Resume at the checkpoint that matches your app. **Create greeting** is the [baseline](#confirm-the-baseline). **Save partner greeting** is the [completed update](#confirm-the-home-page-update). If the app has not been installed, continue with [Get the baseline ready](#get-the-baseline-ready).

</details>

### Get the baseline ready

Set the mapping for both deployments. The mapping generated during setup sends both packages to the same exercise app.

```bash
E29_MAPPING="$E29_WORK/private/e29-mapping.properties"
```

On an empty target, install the partner’s prebuilt 1.1.4 ZIP. If your exercise target already has the baseline, skip the partner clone, download, and install steps and go to [Confirm the baseline](#confirm-the-baseline). If the app already shows **Save partner greeting**, go to [Confirm the Home page update](#confirm-the-home-page-update).

::: {.cli}

### Acquire the partner checkout for the baseline release

Clone the partner at the baseline tag so SQLcl uses the project configuration that goes with the 1.1.4 release.

```bash
git clone --branch training-bug69-legacy \
  https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git \
  "$E29_WORK/APEX_CICD_E.29_Foundation_2x"
```

:::

::: {.vscode}

### Clone the partner for the baseline

Use **Git: Clone** to get the partner’s project configuration for the 1.1.4 baseline deployment.

![Clone the release repository at its first use.](screenshots/steps/partner-clone-command.png){style="--preview-width: 55.74%"}

Enter `https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git`.

![Partner repository to clone for the baseline release.](screenshots/steps/partner-clone-url.png){style="--preview-width: 55.74%"}

Select the exercise folder as the parent so the partner clone sits beside the progress checkout.

![Destination for the partner release checkout.](screenshots/steps/partner-destination.png){style="--preview-width: 55.74%"}

Open the cloned folder. Confirm **APEX_CICD_E.29_Foundation_2x** in Explorer.

![Explorer shows the partner release checkout.](screenshots/steps/partner-open.png){style="--preview-width: 27.78%"}

:::

### Download the baseline ZIP {#download-and-verify-the-baseline-zip}

The partner already built the 1.1.4 baseline ZIP and attached it to the [`training-bug69-legacy` release on GitHub](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-legacy). Download the ZIP into the partner checkout’s `artifact` directory so SQLcl can install it in the deployment step.

```bash
gh release download training-bug69-legacy \
  --repo rstyczynski/APEX_CICD_E.29_Foundation_2x \
  --pattern e29-baseline-bug69-1.1.4.zip \
  --dir "$E29_WORK/APEX_CICD_E.29_Foundation_2x/artifact"
```

::: {.vscode}

### Select the partner baseline release {#select-the-verified-partner-baseline}

Check out the partner’s baseline tag so the first installation uses the baseline’s own project configuration and SQLcl version.

```bash
git -C "$E29_WORK/APEX_CICD_E.29_Foundation_2x" switch --detach training-bug69-legacy
```

:::

### Check the selected lab and baseline source {#check-foundation-readiness}

For the E.31 default local stack, create the E.32 descriptor below at an unused path in your private home directory. It references the existing instance record; it contains no password. Confirm `FREE/FREEPDB1`, both ports and the password cache against the instance guide. The subshell refuses to overwrite an existing descriptor. To reuse a correct descriptor, skip creation and retain its path in `E29_READINESS_TARGET`. This descriptor is for E.32; do not export it as `APEX_TRAINING_TARGET`, whose existing-PDB helper uses a different format.

```bash
E29_READINESS_TARGET="$HOME/.config/apex-cicd/foundation-target-e29.json"
mkdir -p "$HOME/.config/apex-cicd"
(umask 077; set -C; cat > "$E29_READINESS_TARGET" <<JSON
{
  "service": "$E29_DB_CONNECT",
  "ords": "$E29_ORDS_URL",
  "database": "FREE",
  "pdb": "FREEPDB1",
  "password_file": "$HOME/.config/apex-cicd/passwords.json",
  "password_record": "apex-cicd/foundation/default",
  "podman_connection": "apex-cicd"
}
JSON
)
```

#### Understand the read-only readiness check

The check reads the selected tools, committed SQLcl metadata, GitHub API permissions and Git HTTPS access, the native Podman instance binding, Oracle identity/APEX registry/workspace, ORDS and static assets. It uses the private SYS credential for read-only SQL, removes its temporary connection script, and performs no installation, DDL, DML or deployment. The following expandable explanation shows the complete SQL wrapper and both bodies used by E.32 before the invocation.

<details>
<summary>View the E.32 readiness SQL</summary>

Before the readiness invocation below, the adapter validates the selected tools, Git metadata and local instance binding. Only then does it read the existing private SYS credential and connect to the selected PDB as SYSDBA. It writes a mode0600 temporary SQLcl script, disables history/updates and removes that script afterward. No DDL, DML, commit, installation or PROJECT operation occurs. Both invocations use the following wrapper. Angle-bracket fields below are runtime substitutions, never literal credentials: the service/database/PDB come from the validated descriptor; the password stays private; the body and marker are shown immediately afterward.

```sql
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
connect SYS/"<private-password>"@<selected-service> as sysdba
begin
  if nvl(upper(sys_context('USERENV','DB_UNIQUE_NAME')), '-') <> '<expected-database>'
    or nvl(upper(sys_context('USERENV','CON_NAME')), '-') <> '<expected-pdb>'
    or nvl(sys_context('USERENV','SESSION_USER'), '-') <> 'SYS'
  then raise_application_error(-20440, 'Unexpected training database, PDB or user'); end if;
end;
/
<body-below>
prompt <marker-below>
exit success
```

The first body records the native database release and actual identity, and requires one VALID APEX24.2 registry entry. Its marker is `FOUNDATION_NATIVE_READY`.

```sql
set heading off feedback off pages 0 serveroutput on
select 'FOUNDATION_DATABASE_RELEASE=' || version_full from v$instance;
select 'FOUNDATION_DB=' || upper(sys_context('USERENV','DB_UNIQUE_NAME')) || '/' || upper(sys_context('USERENV','CON_NAME')) from dual;
declare n number; begin
  select count(*) into n from dba_registry where comp_id='APEX' and status='VALID' and version like '24.2.%';
  if n <> 1 then raise_application_error(-20441,'Expected APEX24.2 VALID'); end if;
end;
/
```

The second complete body confirms the selected APEX release and exactly one unlocked ordinary LAB_USER in E1_DEV_C. Its marker is `APEX_TRAINING_WORKSPACE_READY`. Any SQL/native error, missing marker or timeout fails the check; private diagnostics are reduced to safe native error codes in the report. Independent HTTP checks still report their own observations.

```sql
declare
  matches number;
begin
  select count(*) into matches from apex_release where version_no like '24.2.%';
  if matches <> 1 then raise_application_error(-20441, 'Expected APEX 24.2'); end if;
  select count(*) into matches from apex_workspace_apex_users
    where workspace_name = 'E1_DEV_C' and user_name = 'LAB_USER'
    and is_admin = 'No' and is_application_developer = 'No' and account_locked = 'No';
  if matches <> 1 then raise_application_error(-20442, 'Expected an unlocked ordinary LAB_USER'); end if;
end;
/
```

Source: `scripts/foundation.py` queries and `docs/training/scripts/existing_target.py` connection_sql, identity_sql, run_sql and check_apex_with. The fenced bodies reproduce those sources; the wrapper explicitly shows every runtime substitution rather than exposing the generated credential file.

</details>

Run from the exercise's Bash terminal. The partner baseline checkout supplies the actual metadata for this first deployment; the receiver needs write access for your later PR and the partner needs read access.

```bash
bash "$FOUNDATION_CHECKOUT/scripts/foundation.sh" check --lesson E29 --operation database \
  --repo rstyczynski/APEX_CICD_E.29:write \
  --repo rstyczynski/APEX_CICD_E.29_Foundation_2x:read \
  --project "$E29_WORK/APEX_CICD_E.29_Foundation_2x" \
  --target "$E29_READINESS_TARGET"
```

Continue only after `FOUNDATION_READY`. `FOUNDATION_ACTION_REQUIRED` returns nonzero: correct the named tool, repository, credential or endpoint problem and repeat. Setup and checks print timestamped JSON and HTML report paths; keep the reports as observations of that run. Readiness does not push and cannot promise a future branch-protection decision. Repeat the check after changing the source checkout, tools or target.

**Operator-supplied PDB:** E.32 database readiness currently supports the E.31 local Podman instance record. It does not qualify a separately hosted or unregistered PDB. For that explicit route, skip the descriptor and E.32 database check, retain `E29_DB_ROUTE=existing`, and use E.29's endpoint/identity/workspace guards and pinned tool checks. Keep your operator's supplied password; do not manufacture a local instance record to pass readiness.

### Deploy the baseline only on the prepared replay target

Run this once on the empty training schema. If SQLcl reports `Unknown connection e29_target`, finish [schema and connection setup](#create-the-migration-schema-and-save-its-sqlcl-connection) in this Bash session, then retry the deploy.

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

Sign in as `LAB_USER`. For the E.31 default stack, retrieve only that account from the private home cache in a private interactive terminal. Use the same E.32 setup checkout selected in [Set up Java and SQLcl](#check-the-tools-before-you-start). The command reuses `FOUNDATION_CHECKOUT`, defaulting to `$HOME/foundation-setup` in a new terminal. If you chose another directory, set `FOUNDATION_CHECKOUT` to that existing checkout first. It prints the selected cached value and refuses redirected output. Do not record the terminal or paste the value into chat.

```bash
FOUNDATION_CHECKOUT="${FOUNDATION_CHECKOUT:-$HOME/foundation-setup}"
python3 "$FOUNDATION_CHECKOUT/scripts/apex-lab.py" password \
  --connection apex-cicd --lab foundation --stack default get LAB_USER
```

Use the same `--cache` path if you selected a custom home cache. If the password was changed on the server, update the cache using the hidden prompt described in the E.31 reference and verify it; the cache update does not change the server password. For an operator-supplied PDB, use the password supplied by your operator or the one you saved during [workspace initialization](#run-initialization).

<p class="e29-app-fallback">Open the app URL shown by initialization.</p>

On macOS, you can also print the app URL and open it in your default browser.

```bash
cat "$E29_WORK/private/e29-app-url"
open "$(cat "$E29_WORK/private/e29-app-url")"
```

Confirm that the Home page title is **APEX Delivery Laboratory** and the button reads **Create greeting** before preparing the update.

::: {.e29-home-checkpoint .e29-home-baseline}
![Baseline APEX Home page with the Create greeting button outlined.](screenshots/original-home.png)<span class="e29-control-outline" aria-hidden="true"></span>
:::

Once you see **Create greeting**, continue to Chapter 2 to receive the partner change.

## 2. Select the actual Home-page change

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

#### 3. Fetch the 1.1.4 baseline tag

Fetch the partner’s baseline tag into the receiver. It contains the original Home page and the SQLcl installer that reads the lab’s mapping for both deployments.

::: {.cli}

```bash
git fetch partner tag training-bug69-legacy
```

:::

::: {.vscode}

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" fetch partner tag training-bug69-legacy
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

Start your local `receive-e29-<suffix>` branch at `training-bug69-legacy`. The suffix comes from the exercise folder name. The diagram calls this suffix `<run>`. Both GitHub branches use it to give each run its own PR.

```bash
suffix=${E29_WORK##*.}
```

::: {.cli}

```bash
git switch -c "receive-e29-$suffix" training-bug69-legacy
```

:::

::: {.vscode}

Select **Source Control: Focus on Graph View**. In the Graph reference picker, select the tag **training-bug69-legacy**. Locate **build: freeze native BUG-69 legacy release 1.1.4**.

![The built-in Source Control Graph command.](screenshots/steps/graph-command.png){style="--preview-width: 55.74%"}

Select the baseline row and open its context menu (Shift+F10 or right-click). Confirm that the row carries the `training-bug69-legacy` tag. On that same row select **Create Branch…**.


Name the branch `receive-e29-<suffix>` using your run’s suffix and press Enter. The screenshots in this chapter show the earlier example name `receive-partner-page`.

![The branch name prompt in the earlier VS Code replay.](screenshots/steps/branch-name.png){style="--preview-width: 55.74%"}

Check the branch label on the baseline before picking.


:::

::: {.vscode}

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" branch --show-current
```

Expect `receive-e29-<suffix>`. Before continuing, confirm the branch points to the starting tag. A successful check prints nothing.

```bash
training_start=$(git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" rev-parse HEAD) &&
  recorded_start=$(git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" rev-parse 'training-bug69-legacy^{commit}') &&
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
git --no-pager diff training-bug69-legacy HEAD -- src
```

:::

::: {.vscode}

In the Graph reference picker select your `receive-e29-<suffix>` branch and confirm.

![Select the receiving branch.](screenshots/steps/receiver-filter.png){style="--preview-width: 55.74%"}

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
  recorded_start=$(git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" rev-parse 'training-bug69-legacy^{commit}') &&
  test "$training_start" = "$recorded_start"
```

#### 11. Verify the received source {#verify-the-received-source}

Fetch the reference pick that was reviewed in the receiving pull request.

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" fetch origin tag training/e29/page-pick
```

Compare its APEX source with your exercise branch. A successful comparison prints nothing.

```bash
git -C "${E29_WORK:?Set the exercise folder}/APEX_CICD_E.29" --no-pager diff --exit-code training/e29/page-pick HEAD -- \
    src/database/e29_author/apex_apps
```

:::

::: {.cli}

Continue below with your cherry-pick on `receive-e29-<suffix>`, before opening the PR.

:::

### Stage and verify the received update {#stage-the-received-update}

Do this **before opening the PR**. The Home cherry-pick has changed `src`; SQLcl PROJECT must generate the matching deployment files under `dist`. Git's `git add` is a separate operation that prepares those generated files for a commit.

Use the same Bash session and saved `e29_target` connection from Chapter 1. In VS Code, use the integrated Bash terminal for these native SQLcl commands. Keep the approved E.29 Java/SQLcl environment selected.

#### Create the local comparison branch

Run in the receiver checkout. This local branch stays at the partner's 1.1.4 baseline throughout the build; the PR later advances its remote counterpart.

```bash
cd "$E29_WORK/APEX_CICD_E.29"
git branch "main-e29-$suffix" training-bug69-legacy
```

#### Include the practice-branch CI correction

The frozen baseline includes the earlier workflow, which listens only for PRs targeting `main`. Fetch the receiver's immutable correction tag from `origin` and cherry-pick its single CI-support commit. It includes the practice trigger and a scoped Git whitespace attribute for SQLcl-generated APEX XML.

```bash
git fetch origin tag training/e29/practice-check-trigger-v2
```

```bash
git cherry-pick training/e29/practice-check-trigger-v2
```

It adds `main-e29-*` to the native pull-request branch filter and preserves native template line-end spaces only for `dist/releases/apex/**/*.xml`. Hand-authored source and other whitespace diagnostics remain checked. The required job, SQLcl build, PROJECT verification and branch protections remain unchanged.

#### Check the toolchain and generate the distribution

The compatibility check compares project metadata with the actual SQLcl release/build. Continue only with **25.4.1.0, build 25.4.1.022.0618**.

```bash
e29_check_project
```

`project stage` compares this receiving branch with the local baseline and generates the APEX deployment copy, its native installer XML, and the next-release changeset directory. `project verify` then checks the source, distribution and project against the same baseline. These commands prepare and inspect files; they do not deploy the Home update. The existing per-run mapping is still supplied at deployment.

The block records the native output in this exercise's private log. `e29_check_log` displays it, rejects SQLcl/Oracle failure diagnostics even when SQLcl returns success, and requires the completion marker.

```bash
sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
  > "$E29_WORK/private/pre-pr-stage-verify.log" 2>&1 <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project stage -branch-name main-e29-$suffix
project verify -compared-branch-name main-e29-$suffix -verbose
prompt E29_NATIVE_COMPLETE
exit
SQL
e29_check_log "$E29_WORK/private/pre-pr-stage-verify.log"
```

```text
Stage processing completed, please review and commit your changes to repository
Errors:     0
E29_NATIVE_COMPLETE
```

#### Review and commit the generated files

Inspect the generated distribution before adding it to the PR. Expect the updated APEX SQL/XML under `dist/releases/apex/f829001` and a changeset directory under `dist/releases/next`. Existing numbered release directories and the project's SQLcl version remain unchanged.

```bash
git status --short
git --no-pager diff -- dist/releases
```

Git-stage the generated files, then review the complete staged diff, including new files.

```bash
git add -- dist/releases
git --no-pager diff --cached -- dist/releases
```

Commit the reviewed SQLcl output on your receiving branch.

```bash
git commit -m "build: stage the received Home page update"
```

Continue to Chapter 3. Your PR will contain both the received source and its matching generated distribution, allowing `receiving-native` to verify the actual proposed merge.

## 3. Open and review a receiving pull request {#review-the-current-candidate-and-native-refusalrecovery}

Continue in the Bash session you used in the previous chapters, with the receiving exercise branch checked out. In VS Code, run the commands below in the integrated Bash terminal.

```bash
cd "$E29_WORK/APEX_CICD_E.29"
```

### 1. Push the PR base

The receiver’s shared `main` already contains the Home page change. Push the local `main-e29-<suffix>` comparison branch created before staging as your PR base. It still points at the 1.1.4 tag.

```bash
git push origin "main-e29-$suffix"
```

GitHub will advance this branch when you merge the PR. Your local copy stays at 1.1.4 for SQLcl’s build comparison.

### 2. Push the prepared PR head {#push-your-cherry-pick-as-the-pr-head}

Push `receive-e29-<suffix>`, including the Home source, generated distribution and CI correction. It becomes the PR head.

```bash
git push origin "receive-e29-$suffix"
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

The earlier example screenshots predate the workflow correction. Your PR also includes `.github/workflows/receiving.yml`; confirm that its only change adds the practice-branch filter. Also review `.gitattributes`: its scoped rule accepts SQLcl-generated XML line-end spaces. Review the two APEX source files and their matching generated `dist/releases/apex/f829001` SQL/XML. The new `dist/releases/next` changeset directory belongs to this update. Existing numbered release directories should not change.

Wait for **receiving-native** to pass before merging. It starts a disposable Oracle Free service on the GitHub runner to provide the native verification connection; the image download is normal setup for that job. It validates the candidate rather than deploying your lesson app. It runs GitHub's PR merge candidate through the pinned SQLcl PROJECT verification in a temporary Oracle service. **Queued** or **In progress** has a run link. **Expected — Waiting for status to be reported** without a run means the required result has not been produced; check that the head includes the workflow correction rather than bypassing protection.

### 5. Merge the reviewed practice PR

After reviewing the diff and seeing a successful `receiving-native` result on the current candidate, merge your PR into the base for your run. GitHub advances your `main-e29-` branch.

```bash
gh pr merge "$E29_PR_URL" --repo rstyczynski/APEX_CICD_E.29 --merge
```

Chapter 4 checks out the merge commit from this PR. SQLcl PROJECT turns the reviewed Home page source at that commit into the update ZIP you deploy.

## 4. Build and deploy the Home page update {#deploy-the-reviewed-page-and-verify-its-greeting}

Use the PR merge commit to build the 1.2.1 ZIP. Deploy it to the same app you confirmed in [Chapter 1](#confirm-the-baseline).

### Check out your merged PR {#select-the-verified-receiving-release}

After merging your PR, pull GitHub’s merged `main-e29-<suffix>` into your local `receive-e29-<suffix>` branch. `--ff-only` stops if Git cannot advance your receive branch directly to the merge. Your local `main-e29-<suffix>` stays at 1.1.4 for comparison; the distribution was already staged and reviewed in the PR.

```bash
cd "$E29_WORK/APEX_CICD_E.29" &&
  git switch "receive-e29-$suffix" &&
  git pull --ff-only origin "main-e29-$suffix"
```

### Recheck the merged source and local lab

For the E.31 local route, repeat the read-only check explained in [Chapter 1](#check-foundation-readiness), this time selecting the receiver checkout containing your merged PR. Use the same `FOUNDATION_CHECKOUT`, descriptor and Bash environment. This validates the merged source and distribution you are about to release; the earlier baseline check covered the partner checkout. For the operator-supplied PDB route, continue with the E.29 compatibility check below.

```bash
bash "$FOUNDATION_CHECKOUT/scripts/foundation.sh" check --lesson E29 --operation database \
  --repo rstyczynski/APEX_CICD_E.29:write \
  --repo rstyczynski/APEX_CICD_E.29_Foundation_2x:read \
  --project "$E29_WORK/APEX_CICD_E.29" \
  --target "$E29_READINESS_TARGET"
```

Continue only after `FOUNDATION_READY` for the local route.

### Check SQLcl compatibility

Use the same approved SQLcl release and build throughout the local build and in the CI pipeline. Staging, verification, packaging, and deployment must all use the toolchain qualified for the selected project revision. This check compares the project’s declared release with the SQLcl executable on your PATH and checks the full build number.

```bash
e29_check_project
```

Continue when the check reports SQLcl **25.4.1.0, build 25.4.1.022.0618** and exits successfully.

### Release the reviewed distribution {#download-and-verify-the-home-page-update}

The PR already contains the native staged distribution. From its merged commit, `project release` moves the reviewed next-release work into version **1.2.1** and updates release metadata. There is no second `project stage` here.

```bash
sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
  > "$E29_WORK/private/release-1.2.1.log" 2>&1 <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project release -version 1.2.1
prompt E29_NATIVE_COMPLETE
exit
SQL
e29_check_log "$E29_WORK/private/release-1.2.1.log"
```

### Commit the generated release locally

Review the native changes: the staged next-release directory is now under `dist/releases/1.2.1`, release changelogs are updated, and project metadata records 1.2.1. Commit these native release changes before generating the archive, so packaging starts from a clean Git state descended directly from your reviewed merge.

```bash
git status --short
git --no-pager diff -- .dbtools/project.config.json dist/releases
```

```bash
git add -- .dbtools/project.config.json dist/releases
git commit -m "build: record the 1.2.1 Home page release"
```

### Generate the 1.2.1 update ZIP

`project gen-artifact` packages the committed release into the receiver's ignored `artifact` directory. It does not restage or deploy the app. Keep the release commit local and deploy the resulting ZIP in the next step.

```bash
sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
  > "$E29_WORK/private/package-1.2.1.log" 2>&1 <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
project gen-artifact -name e29-page -version 1.2.1 -format zip
prompt E29_NATIVE_COMPLETE
exit
SQL
e29_check_log "$E29_WORK/private/package-1.2.1.log"
```

```text
Your artifact has been generated e29-page-1.2.1.zip
E29_NATIVE_COMPLETE
```

In a fresh exercise, `git status --short` now prints nothing. The archive is generated from the committed native release, whose parent is the reviewed PR merge.

### Deploy the Home page update

Deploy the ZIP you just built to the same exercise app. Continue after SQLcl reports `Liquibase: Update has been successful`.

```bash
(
  cd "$E29_WORK/APEX_CICD_E.29" &&
  e29_check_project &&
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target <<SQL
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/e29-page-1.2.1.zip
exit
SQL
)
```

### Confirm the Home page update

If prompted, sign in as `LAB_USER` with the password you used for [the baseline](#confirm-the-baseline). For the E.31 default stack, repeat the private-cache lookup from that step in your private interactive terminal; reuse the same E.32 `FOUNDATION_CHECKOUT` and any custom `--cache` selection.

```bash
FOUNDATION_CHECKOUT="${FOUNDATION_CHECKOUT:-$HOME/foundation-setup}"
python3 "$FOUNDATION_CHECKOUT/scripts/apex-lab.py" password \
  --connection apex-cicd --lab foundation --stack default get LAB_USER
```

For an operator-supplied PDB, use the `LAB_USER` password you saved during [workspace initialization](#run-initialization) or received from your lab operator.

<p class="e29-app-fallback">Reload the same app you opened for the baseline.</p>

On macOS, you can also print the app URL and open it in your default browser.

```bash
cat "$E29_WORK/private/e29-app-url"
open "$(cat "$E29_WORK/private/e29-app-url")"
```

Confirm the browser tab title is **Hello/World - partner update** and the Home page button reads **Save partner greeting**.

::: {.e29-home-checkpoint}
![Updated APEX Home page with the Save partner greeting button outlined.](screenshots/updated-home.png)<span class="e29-control-outline" aria-hidden="true"></span>
:::

Once you see **Save partner greeting**, you have finished E.29.

## Cleanup

Run this with the same two endpoint values to remove the exercise app and schema. The workspace and `LAB_USER` remain available for your next run. Cleanup uses the same database route as [initialization](#run-initialization). It retains the E.31 stack, its private password cache, the E.32 tool selections, setup checkouts and readiness descriptor/reports outside the exercise folder. It does not invoke stack replacement or destruction. For your own PDB, enter its SYS password at the hidden prompt. Keep the target if you plan to use it for the advanced exercise. After database cleanup, answer `y` to remove the entire exercise folder, including its checkouts and logs, or press Enter to keep it. Save any logs you need before choosing `y`.

```bash
cd "$E29_WORK/.." &&
  bash "$E29_PROGRESS/sprint-work/E.29/cleanup.sh" "$E29_WORK"
```

::: {.cli}

[Next lesson · E.30 Partner branches and releases (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=cli)

:::

::: {.vscode}

[Next lesson · E.30 Partner branches and releases (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=vscode)

:::

## Version history

### 3.3.2 · Updated 2026-12-13 22:00 UTC+0100

1. Move native SQLcl stage and verification before PR creation in both modes. Review and commit the generated distribution with the received source, then require receiving-native to pass. Release, commit the native release metadata, and package the reviewed distribution after merging, without restaging. [BUG-204](../../BUGS.md#bug-204--e29-practice-source-is-merged-before-its-native-distribution-is-staged) · [Verification](tests/bug204-staging-before-pr.md)
2. Include the receiver's pinned CI-support correction on practice heads created from the historical baseline. The native receiving check matches both `main` and `main-e29-*` PR targets. [BUG-203](../../BUGS.md#bug-203--e29-practice-pr-requires-a-check-that-does-not-trigger)

3. Restore a shared clone-first entry that runs from `~` in both local and hosted editions, before repository discovery. Remove the local-preview entry that assumed an existing checkout. [BUG-206](../../BUGS.md#bug-206--e29-local-entry-runs-repository-discovery-before-cloning)

4. Preserve native SQLcl APEX XML template line-end spaces with a scoped Git attribute, retaining all other source diagnostics and native verification. [BUG-205](../../BUGS.md#bug-205--native-sqlcl-installer-xml-is-rejected-for-template-whitespace)

### 3.3.1 · Updated 2026-12-13 21:12 UTC+0100

1. Both LAB_USER sign-in steps reuse the existing E.32 setup checkout (`FOUNDATION_CHECKOUT`, default `$HOME/foundation-setup`) instead of assuming a second checkout at `$HOME/apex-cicd-training-progress`. Preserve an explicitly selected custom setup path. [BUG-202](../../BUGS.md#bug-202--e29-password-lookup-assumes-an-uncreated-setup-checkout) · [Verification](tests/bug202-password-checkout.md)

### 3.3.0 · Updated 2026-12-13 20:40 UTC+0100

1. Adopted E.31's default APEX 24.2 stack lifecycle, persistent private password cache and account retrieval, with explicit replacement and existing-PDB boundaries.
2. Adopted E.32's private tool selections and environment, pinned E.29 builds, and read-only baseline/merged-source readiness checks in both modes. The published exercise helpers use `training/e29/walkthrough-v3.3.0`; the independently acquired E.32 setup supplies the new commands.
3. Local documentation validation and replay limits are recorded in [the integration check](tests/e31-e32-lesson-update.md). The record distinguishes fresh checks, reused native evidence and publication verification.


### 3.2.2 · Reopen an existing exercise

1. Setup allocates a separate schema and app ID for each fresh run. Rerunning the start command resets the target recorded in the current exercise folder. Both deployments use its generated mapping. [BUG-183](../../BUGS.md#bug-183--a-fresh-e29-run-collides-with-an-existing-target)

### 3.2.1 · Local Podman administration

1. Initialization and cleanup use Oracle OS authentication inside the local Podman container. An external training PDB uses the SYS password supplied by its operator. [BUG-176](https://github.com/rstyczynski/APEX_CICD/blob/main/BUGS.md#bug-182--e29-prompts-for-sys-on-the-local-podman-lab)

### 3.2.0 · Updated 2026-12-10

1. Chapter 1 uses one setup command for both database routes. It creates the APEX workspace and browser account on an empty training PDB and prepares the exercise schema and SQLcl connection.

### 3.1.1 · Updated 2026-12-10 17:13 UTC+01:00

1. Added a two-line Bash step at the start of both modes to set the Oracle service and ORDS URL. The example uses the local Podman endpoints and learners can substitute their own training endpoints.

### 3.1.0 · Updated 2026-12-10 16:43 UTC+01:00

1. Documented the default Oracle service and ORDS endpoint, and added a selectable training PDB for CLI and VS Code.
2. Connected provisioning and cleanup to the same Oracle service through SQLcl. Both deployments use the saved exercise connection, and the browser checkpoint uses the selected ORDS endpoint.

### 3.0.6 · Updated 2026-12-10 16:20 UTC+01:00

1. Added GitHub Releases to the branching diagram and explained how E.29 uses release assets to distribute deployment ZIPs.

### 3.0.5 · Updated 2026-12-10 15:44 UTC+01:00

1. Added the local commit step for the SQLcl-generated release files in both modes. The deployment ZIP stays in `artifact`. [BUG-175](../../BUGS.md#bug-175--e29-leaves-the-generated-release-uncommitted)

### 3.0.4 · Updated 2026-12-10 14:38 UTC+01:00

1. Optional cleanup now offers to remove the entire exercise folder after database cleanup.

### 3.0.3 · Updated 2026-12-10 14:02 UTC+01:00

1. Reordered both modes to install and confirm 1.1.4 in Chapter 1, receive the change in Chapters 2 and 3, then build and deploy 1.2.1 from the merge in Chapter 4.
2. Replaced the inline Bash and SQL in optional cleanup with one script invocation.

### 3.0.2 · Updated 2026-12-10 13:28 UTC+01:00

1. Replaced the inline tool-check script with one command in both modes. The progress checkout comes first so the script is available. [BUG-174](../../BUGS.md#bug-174--e29-displays-the-entire-startup-tool-check)

### 3.0.1 · Updated 2026-12-10 13:11 UTC+01:00

1. Restored the branching diagram in both modes using the project’s Draw.io style and labeled the merge that produces the 1.2.1 package.

### 3.0.0 · Updated 2026-12-10 10:08 UTC+01:00

1. Both modes now build the 1.2.1 update from the learner’s own merged PR with SQLcl PROJECT and deploy the resulting ZIP to the app installed from the prebuilt 1.1.4 baseline. [BUG-173](../../BUGS.md#bug-173--e29-practice-pr-does-not-produce-the-deployed-update)

### 2.1.3 · Updated 2026-12-10 10:02 UTC+01:00

1. Explained that the partner built and published the baseline ZIP before the exercise. [BUG-172](../../BUGS.md#bug-172--e29-baseline-download-does-not-explain-where-the-zip-came-from)

### 2.1.2 · Updated 2026-12-10 08:16 UTC+01:00

1. Removed ZIP verification from the learner deployment steps in both modes. Download only the published ZIP for each release. [BUG-171](../../BUGS.md#bug-171--e29-asks-learners-to-requalify-published-zips)
2. Removed the old receiver release inspection and explained that the tagged checkouts provide the SQLcl project configuration.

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
