# Prepare Foundation tools and check your lesson

E.32 learner reference. Native functional qualification and actual terminal/browser interactions pass on the documented existing Mac. A separate clean macOS desktop is not required. Prerequisites2.1.0 is published and verified live; see the [publication evidence](sprint_E.32_publication.md).

[Walkthrough](sprint_E.32_increment_demo.md) · [Foundation prerequisites](../../docs/training/prerequisites.html) · [Requirement evidence](sprint_E.32_requirements_evidence.md)

## Start a fresh macOS Bash session

Use supported macOS with Apple Command Line Tools, network access to Homebrew/GitHub/Oracle, and permission to install native packages. The qualified vendor downloads in this edition target Apple Silicon; compatible existing tools can be selected explicitly. Windows and Linux execution are deferred. Tool installation and database installation are separate operations. Git-only lessons can keep the database stopped.

If Homebrew is absent, use the official installation at <https://brew.sh/>. Its installer explains any administrator action and post-install shell setup. Install Python and Git through Homebrew if your machine does not yet have them. These are native installers; Foundation does not implement a package manager.

```bash
/opt/homebrew/bin/brew install git gh python
export PATH="/opt/homebrew/bin:$PATH"
```

On an Intel Mac with native Homebrew, use `/usr/local/bin/brew` and `/usr/local/bin` in the PATH assignment. Do not substitute an Apple Silicon binary path on Intel. The qualified Oracle/Temurin download route currently requires Apple Silicon; an unsupported request refuses before installation.

### Acquire the setup checkout

The immutable qualified E.32 tool snapshot supplies Foundation and its runtime helpers. Its fixed tag and source identity are retained in the release evidence; the tag name is historical. The shared prerequisites use the same acquisition route.

Start anywhere in a new Bash terminal. The following sequence creates a new named directory under your home and gets the setup code; choose another unused directory if it already exists. The fixed candidate repository is private. The preceding native bootstrap installs GitHub CLI and explicitly exposes native Homebrew tools in this fresh terminal. First accept the owner’s invitation using your existing authorized GitHub account, then authenticate/configure Git HTTPS below before cloning. These commands do not grant repository access; ask the owner if the invitation or access is absent. Do not copy tokens into remote URLs or files.

```bash
gh auth login --hostname github.com --git-protocol https --web
gh auth setup-git --hostname github.com
```

```bash
FOUNDATION_CHECKOUT="$HOME/foundation-setup"
git clone --branch training/e32/readiness-candidate-v2 \
  https://github.com/rstyczynski/APEX_CICD_E.32.git "$FOUNDATION_CHECKOUT" &&
  cd "$FOUNDATION_CHECKOUT" &&
  cd "$(git rev-parse --show-toplevel)"
```

### Install or explicitly retain tools

The setup command asks native Homebrew for current stable Bash, Git, GitHub CLI, Python, Java, Podman CLI and SQLcl, then installs/upgrades those selections. It discovers Homebrew at its native prefix even when your fresh PATH contains only macOS system directories. It prints requested/resolved/actual versions and executable paths and saves a private home configuration. It does not create/start a VM or database. It may update existing native packages; retain a tool explicitly when you manage that installation yourself.

```bash
bash scripts/foundation.sh setup
```

The final lines give a JSON observation snapshot and a standalone HTML page. `FOUNDATION_READY` here means tool setup completed, not database or lesson readiness. Latest Java/SQLcl can be installed but still conflict with a historical lesson. Keep the report or open it with VS Code’s `code` command, which must be on PATH for file-viewing examples.

To retain existing compatible tools, repeat `--use` for each selected tool and include its absolute executable path. The path is never silently replaced. `--tools` limits this explicit setup to the tools named; it does not install a database or start Podman.

```bash
bash scripts/foundation.sh setup --tools bash,git,gh,python \
  --use bash="$(command -v bash)" \
  --use git="$(command -v git)" \
  --use gh="$(command -v gh)" \
  --use python="$(command -v python3)"
```

### Select the build required by your lesson

The maintained E.29 route requires SQLcl25.4.1.0, qualified build25.4.1.022.0618. The maintained E.30 standalone v5 route requires SQLcl25.4.2.0, qualified build25.4.2.37.1654. The selected Git checkout’s committed project metadata owns the release requirement; E.32 keeps the independently qualified full-build mapping. A different or unknown release refuses. Never edit project metadata to make the check accept a client.

The following explicit selections use the checksum-pinned vendor distributions, outside checkout scratch. They can coexist with latest Homebrew installations. The Java build matches the lessons’ existing handoff check. Choose the SQLcl command for your lesson, not both in one selection.

```bash
bash scripts/foundation.sh setup --tools java,sqlcl \
  --select java=21.0.12.1+1 --select sqlcl=25.4.1.022.0618
```

For the E.30 standalone v5 checkout:

```bash
bash scripts/foundation.sh setup --tools java,sqlcl \
  --select java=21.0.12.1+1 --select sqlcl=25.4.2.37.1654
```

An explicit unavailable version prints an actionable refusal and preserves the existing configuration. Use `brew info` to inspect native versions or retain an already installed compatible path; Foundation never substitutes another release.

### Use the selections in this terminal

The environment command reads your private selection file and emits shell-quoted PATH/JAVA_HOME exports. It installs nothing. Apply it in every new Bash terminal, including the VS Code integrated terminal. Keep this environment for the lesson’s next read-only tool check; do not run the older prepared-cache PATH block over it.

```bash
FOUNDATION_CHECKOUT="$HOME/foundation-setup"
FOUNDATION_ENV=$(bash "$FOUNDATION_CHECKOUT/scripts/foundation.sh" env) &&
  eval "$FOUNDATION_ENV"
```

Your configuration defaults to `~/.config/apex-cicd/foundation.json`, mode0600, outside Git and scratch. Use the same `--config` option on setup, check and env for a separate learner-managed selection. Credentials are stored separately and never added to this tool file.

## Check the selected Git operation

Choose the actual repositories for your lesson and transfer direction. Each sender/fetch/review repository uses `:read`; a receiver you will publish to uses `:write`. The check independently reads native GitHub API permissions and uses your selected Git executable for noninteractive HTTPS `ls-remote`. Sign-in alone does not establish access. A read-only review does not need publish permission; a future push can still be refused by branch protections or changed access.

The following E.32 example checks an explicitly selected receiver publication route. Replace the repository identity with the actual receiver assigned by your trainer when following another lesson.

```bash
bash scripts/foundation.sh check --lesson E28 --operation publish \
  --repo rstyczynski/APEX_CICD_E.32:write
```

For review of the real E.32 acceptance [PR1](https://github.com/rstyczynski/APEX_CICD_E.32/pull/1) with read authority only, select the PR explicitly. The probe reads that PR metadata, diff-file visibility and native check-run data for its head. Required token permissions are contents:read, pull-requests:read and checks:read; write permission is unnecessary. A contents-only token may fetch Git but cannot qualify PR review. For a different lesson choose its actual repository and PR number; Git-only fetch uses --operation transfer without --review-pr.

```bash
bash scripts/foundation.sh check --lesson E28 --operation review --review-pr 1 \
  --repo rstyczynski/APEX_CICD_E.32:read
```

Expect numbered passes and `FOUNDATION_READY`. Any failed or blocked result produces a nonzero exit and `FOUNDATION_ACTION_REQUIRED`. Correct every listed problem before continuing. For Git HTTPS failures with working API access, repair the credential helper with `gh auth setup-git` or ask the owner to confirm the exact repository URL and access. Readiness never pushes anything.

E.27/E.28 support Git transfer, review and publication routes in this increment. An explicit database operation or target selection for those lessons refuses; use E.29/E.30 for the supported local database check.

## Check an existing local database lesson

Create/start a local stack separately with the [existing Foundation lab instructions](../../docs/training/prerequisites.html#apex-lab-setup), then select its private E.31 instance record. Existing-stack initialization reports it unchanged; `--replace` is the explicit selected recreation action, and `--delete`/`--destroy` remove only the selected stack. Those commands retain their existing private credentials, native ownership, capacity admission and printable instance guide. Readiness does not call installation or cleanup.

### Inspect the selected native connection

Use the selected Podman CLI to inspect the named connection and machine. These reads do not create or start a VM. If it is absent or stopped, follow the linked existing create/start instructions explicitly. Do not initialize a new stack merely to fix a readiness error.

```bash
podman system connection list
podman machine inspect apex-cicd
podman --connection apex-cicd ps
```

### Describe the intended target

The descriptor contains addresses and references, never password values. The database is Oracle Net; the browser is HTTP. The expected database/PDB names must be confirmed by your operator, not inferred from a running container. The selected instance record and native database/ORDS labels, ports, network and ORDS pool must agree before the route can pass. A separately hosted stack is outside this increment; PBI-139 retains that proposal.

This example names the existing default Foundation instance. Use the actual instance’s names/ports and private password record shown by its instance guide. Create the descriptor at an unused path in a private home directory with mode0600. The subshell uses no-clobber redirection: an occupied path refuses without changing its bytes or permissions. To retain an existing descriptor, skip this creation block and pass its actual path to --target.

```bash
mkdir -p "$HOME/.config/apex-cicd"
(umask 077; set -C; cat > "$HOME/.config/apex-cicd/foundation-target-e32.json" <<JSON
{
  "service": "//127.0.0.1:1521/FREEPDB1",
  "ords": "http://127.0.0.1:8080/ords/",
  "database": "FREE",
  "pdb": "FREEPDB1",
  "password_file": "$HOME/.config/apex-cicd/passwords.json",
  "password_record": "apex-cicd/foundation/default",
  "podman_connection": "apex-cicd"
}
JSON
)
```

### Acquire the exact lesson source

This read-only baseline clone supplies committed SQLcl PROJECT metadata. Use a new directory; it does not provision or deploy a database. The example uses the released E.29 source that the native acceptance checks process.

```bash
git clone --depth 1 --branch v2.0.0 \
  https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git \
  "$HOME/foundation-e29-receiver"
```

The independent E.30 branch uses the following published standalone baseline instead. Select both Java21.0.12.1+1 and SQLcl25.4.2.37.1654 as shown above, then use E30, this checkout and this repository with :read in the readiness command.

```bash
git clone --depth 1 --branch training/e30/standalone-baseline-v5 \
  https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay.git \
  "$HOME/foundation-e30-receiver"
```

### Understand the encapsulated native SQL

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

### Run the read-only check immediately before native work

Pass the exact Git checkout that will be processed, not the setup checkout. Keep the same environment for SQLcl and the existing next tool check. This command reads tools, selected HEAD metadata, GitHub/Git access, native Podman bindings, Oracle identity/registry/workspace, ORDS HTTP and APEX static version. It reads a cached private credential to authenticate but does not rotate it, reset apps, create schemas or deploy anything.

```bash
bash scripts/foundation.sh check --lesson E29 --operation database \
  --repo rstyczynski/APEX_CICD_E.29_Foundation_2x:read \
  --project "$HOME/foundation-e29-receiver" \
  --target "$HOME/.config/apex-cicd/foundation-target-e32.json"
```

The preceding clone acquires the fixed E.29 baseline; use your actual assigned learner clone for subsequent exercise work. For E.30, select E30 and that exercise’s v5 source checkout plus its matching SQLcl build. The check refuses wrong/missing metadata rather than rewriting it. On a mismatched client, select the requested full build, reapply env, then rerun the same check. For a wrong PDB/endpoint or private password mismatch, confirm the operator’s intended target and record; do not silently redirect to a different stack or use replacement as recovery.

### Keep, print, disable or regenerate the report

Each completed setup/check prints its timestamped JSON and HTML paths. The HTML has the same selected tools/results/configuration/next actions as the terminal and labels live observations separately from saved snapshots. Its Print / Save PDF control opens the browser print interface. Private password file/record and a retrieval command are shown without values; use retrieval only in a private terminal when a login actually asks for it.

For an explicit output basename and no new HTML:

```bash
bash scripts/foundation.sh check --lesson E28 --operation review --review-pr 1 \
  --repo rstyczynski/APEX_CICD_E.32:read \
  --output "$HOME/foundation-check-no-html" --no-html
```

The regeneration command below reads that safe JSON snapshot and writes new offline HTML. It does not probe tools, reinstall or mutate the lab. Its historical label means it cannot establish readiness now.

```bash
bash scripts/foundation.sh report \
  --snapshot "$HOME/foundation-check-no-html.json" \
  --html "$HOME/foundation-check-kept.html"
code "$HOME/foundation-check-kept.html"
```

Open the HTML in your browser to use Print / Save PDF. Select a fresh output name for another run; previous reports are retained.

## Use the same route in VS Code

Open this setup checkout in VS Code, choose **Terminal → New Terminal**, and select Bash from the terminal profile menu. Apply the same `foundation.sh env` block in this terminal; it does not inherit another terminal’s variables. Run the same check and inspect its visible terminal result before switching to the lesson’s checkout. The [gallery](screenshots/index.html) contains actual fresh-shell/setup captures and the recovered Code standard, retained-compatible, wrong-build refusal and recovery outcomes in captures13–22. Report rendering, print/PDF and gallery/archive navigation were also exercised. These prepared-host interactions support the native checks; the separate clean macOS desktop requirement has been removed; tutorial2.1.0 release/live verification now passes; see the [publication record](sprint_E.32_publication.md).

## Supporting evidence and limits

The [design](sprint_E.32_design.md) owns implementation choices. [Test results](sprint_E.32_tests.md) owns actual source/tool/target receipts; [requirement checklist](sprint_E.32_requirements_evidence.md) distinguishes mandatory acceptance and unrun work. [Handover](sprint_E.32_handover.md) links the walkthrough/deck, screenshots and [accessible conversation archive](chat/index.html). Prepared-host/fresh-shell evidence does not establish a newly imaged macOS machine, Windows/Linux readiness, or separately hosted stack setup.
