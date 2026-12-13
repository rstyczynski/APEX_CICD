# Install or replace a Foundation Podman stack

Status: native qualification and actual browser sign-in verified; see handover for release state. E.31 / PBI-136.

## What the installer does

Use this platform installer from an APEX_CICD checkout on the qualified Apple Silicon macOS Podman host. It installs the requested catalog release through the existing Oracle SQL*Plus/APEX and ORDS installers. Oracle Free 23.26.3 supports APEX 24.2 with ORDS 25.3, or qualified APEX 26.1 with ORDS 26.1.1. APEX 24.1 failed installation validation and is excluded from new initialization. The catalog pins image digests and APEX archive SHA-256 values. An unsupported request fails before cleanup. Additional releases require a reviewed catalog change and actual qualification.

**Initialization replaces every owned Oracle/APEX stack and its persisted data in the selected lab by default.** Choose `--preserve-existing` with a different stack name and unused ports when retaining an installation. Standalone cleanup deletes selected containers, database data, APEX static files, ORDS configuration, network and secret. It retains image downloads, private password cache and historical evidence. Ambiguous canonical names, foreign labels or unrelated resource consumers cause refusal before cleanup.

Prerequisites are Bash, Python 3.11 or later, Git, curl, unzip, shasum and a running Podman machine/connection. Allow enough memory/disk for each independent database, in addition to retained workloads. This sprint qualifies the prepared apex-cicd engine with 4 CPUs, 12 GiB and a 50-GiB disk. The native bootstrap creates 6 GiB/30 GiB only when that engine is absent; the smaller bootstrap configuration is not the two-stack qualification environment. Review native VM capacity before adding another database. This sprint does not establish a fresh operating-system tool installation or vendor production support. The Foundation setup wrapper reuses its existing pinned Java/SQLcl tool download function. Native PROJECT operations are outside this installer, and lesson use still requires its exact SQLcl release/build.

Use a private Bash terminal. Never enable tracing, record password retrieval or paste secret output into chat. The `code` command must be on PATH to view files. Find the checkout root first:

```bash
cd "$(git rev-parse --show-toplevel)"
code progress/E.31/
```

## Inspect an existing lab before choosing replacement

The adapter's list action inspects native Podman labels, names and resource consumers. It changes no Oracle/Podman resources. It may create the private cache lock/parent if absent. For an original unlabelled lab it recognizes the complete pinned topology, rather than treating a name as proof of ownership.

```bash
python3 scripts/apex-lab.py list --connection apex-cicd --lab foundation
```

Expected: each selected native resource with its stack ID and `READ_ONLY_INVENTORY`. If the engine is unavailable, start its machine explicitly and retry inspection. If ownership is ambiguous, inspect the named native objects and identify the correct lab. There is no blind force option.

## Understand the installation before running it

The Foundation wrapper installs the existing pinned clients, then invokes the same stack initializer as `scripts/cicd-walkthrough-apex-init.sh`. The adapter verifies its supported selection, archive hash, engine, ownership and ports, pulls pinned images, then applies the selected cleanup. It saves fresh generated passwords privately before creating resources so a partial installation remains diagnosable. Native `apex-db-start.sh` creates labelled independent volumes/network/secret and starts Oracle. Oracle's `apexins.sql` installs APEX in FREEPDB1; configuration creates ADMIN, configures APEX REST accounts and unlocks the public gateway. ORDS CLI configures its own volume and starts on loopback. Native SQL and HTTP readback verify the selected releases. With the Foundation wrapper, the existing workspace SQL creates E1_DEV_C and an ordinary LAB_USER on that selected database. Direct initialization without the wrapper does not request this workspace.

The next source section shows the complete project-authored SQL used for installation and verification. Oracle's downloaded APEX installation scripts remain vendor inputs identified by the checked archive.

### Native APEX installation source

Source: `scripts/apex-db-install.sql`. `&1` in verification is the validated requested APEX release. `__LAB_PASSWORD__` is substituted privately from the generated cache, never supplied as a command argument. Native failure directives stop the operation.

```sql
whenever oserror exit failure rollback
whenever sqlerror exit failure rollback
alter session set container=FREEPDB1;
@apexins.sql SYSAUX SYSAUX TEMP /i/
exit
```

### Native selected-release verification

Source: `scripts/apex-db-verify.sql`. `&1` in verification is the validated requested APEX release. `__LAB_PASSWORD__` is substituted privately from the generated cache, never supplied as a command argument. Native failure directives stop the operation.

```sql
whenever oserror exit failure rollback
whenever sqlerror exit failure rollback
set pagesize 100 linesize 200 verify off
alter session set container=FREEPDB1;
select sys_context('USERENV','CON_NAME') as container_name from dual;
select comp_id, version, status, schema from dba_registry where comp_id = 'APEX';
select version_no from apex_release;
declare
  l_version varchar2(128);
  l_status varchar2(128);
  l_owner varchar2(128);
  l_count number;
begin
  select version, status, schema into l_version, l_status, l_owner
  from dba_registry where comp_id = 'APEX';
  if l_status <> 'VALID' or not (l_version = '&1' or l_version like '&1' || '.%') then
    raise_application_error(-20001, 'Expected APEX &1 VALID');
  end if;
  select count(*) into l_count from dba_objects where owner = l_owner and status = 'INVALID';
  if l_count <> 0 then raise_application_error(-20002, 'Invalid APEX objects exist'); end if;
end;
/
prompt APEX_REGISTRY_VALID
exit
```

### Foundation workspace provisioning

Source: `docs/training/scripts/provision-apex-workspace.sql`. `&1` in verification is the validated requested APEX release. `__LAB_PASSWORD__` is substituted privately from the generated cache, never supplied as a command argument. Native failure directives stop the operation.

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

### Platform account configuration

The account configuration supplies the following commands privately to SQL*Plus from the generated defaults. Password placeholders represent private values. The native APEX REST script configures APEX_LISTENER and APEX_REST_PUBLIC_USER. The installer does not echo the supplied passwords.

```sql
whenever oserror exit failure rollback
whenever sqlerror exit failure rollback
set echo off verify off define off
alter session set container=FREEPDB1;
begin
  apex_instance_admin.create_or_update_admin_user(
    p_username=>'ADMIN',p_email=>'admin@localhost',p_password=>'__APEX_ADMIN_PASSWORD__');
  commit;
end;
/
@apex_rest_config_core.sql ./ __ORDS_PASSWORD__ __APEX_REST_PUBLIC_USER_PASSWORD__
alter user ANONYMOUS account unlock;
alter user APEX_PUBLIC_USER account unlock;
exit
```

Private verification connects SYSTEM through the published loopback-mapped port, compares the actual database release, checks ADMIN using the native APEX account API in INTERNAL, and checks LAB_USER in E1_DEV_C when provisioned. It authenticates SYS using SYS_PASSWORD, APEX_LISTENER using ORDS_PASSWORD, APEX_REST_PUBLIC_USER using APEX_REST_PUBLIC_USER_PASSWORD, and the ORDS runtime pool account ORDS_PUBLIC_USER using ORDS_PUBLIC_USER_PASSWORD. Only allowlisted success/version/endpoint markers and native error codes reach normal output; arbitrary diagnostics and echoed SQL remain private. A failed authentication returns nonzero. Direct initialization without --workspace creates no LAB_USER credential; retrieval or update of that unavailable account is refused. A password matching check alone does not establish browser usability; inspect the actual ORDS page as described below.

## Install the default Foundation stack

Run this only after deciding to replace all stacks in `foundation`. Defaults are database 23.26.3, APEX 24.2, stack default, database port 1521 and HTTP port 8080. The private cache defaults to `~/.config/apex-cicd/passwords.json` with parent mode 0700 and file mode 0600. It must remain outside Git and inside your home directory. A custom cache uses `--cache` consistently on every subsequent command. Cleanup marks matching records historical and retains their last cached values after native removal. Reinitializing the same connection/lab/stack ID replaces that entry with fresh defaults; the cache is not a per-generation password archive. A private canonical engine/lab lock and native-identity cleanup receipt live under `~/.config/apex-cicd/lifecycle/`; do not edit or delete a pending receipt to bypass ownership checks.

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --database-version 23.26.3 --apex-version 24.2
```

Expected final output includes `PRIVATE_PASSWORDS_OK`, actual release/build values, `APEX_TRAINING_WORKSPACE_READY`, and `STACK_READY ... http://127.0.0.1:8080/ords/ //127.0.0.1:1521/FREEPDB1`. Oracle/APEX initialization can take several minutes. Do not retry destructive initialization merely because it is still running.

## Keep a second stack and its own connection

The same initializer takes `--preserve-existing`. Choose a different name and free ports. It creates separate data/static/configuration volumes and never shares mutable APEX static files. This is the explicit two-stack option.

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --stack second --preserve-existing \
  --database-version 23.26.3 --apex-version 26.1 \
  --db-port 1522 --http-port 8081
```

The first stack stays at `//127.0.0.1:1521/FREEPDB1` and `http://127.0.0.1:8080/ords/`. The second is `//127.0.0.1:1522/FREEPDB1` and `http://127.0.0.1:8081/ords/`. Use the SYSTEM cache entry for the selected stack for explicit platform work. Lesson schemas and saved connections are created separately by each lesson; a removed stack invalidates their saved endpoints and data.

## Verify and open APEX

The verification action uses native SQL/ORDS and HTTP against the selected target. It privately checks cached passwords and queries actual releases instead of trusting cache metadata. It fails on an expected-release mismatch, invalid registry objects, unavailable service or rejected credentials.

```bash
python3 scripts/apex-lab.py verify --stack default
python3 scripts/apex-lab.py verify --stack second
```

Open the printed APEX Administration Services URL in a browser. Use ADMIN and the selected stack's cached APEX_ADMIN_PASSWORD. Reveal just that entry in a private terminal; it refuses redirected output:

```bash
python3 scripts/apex-lab.py password --stack second get APEX_ADMIN_PASSWORD
```

The ordinary application user is LAB_USER in E1_DEV_C when the Foundation wrapper prepared it. Retrieve the selected LAB_USER entry at its private login prompt. A later lesson must install its application before an application login is possible; the platform installer alone creates no Hello/World application.

## Update the cache after changing a password

This command changes only the cache, after you change the corresponding server password yourself. It uses two hidden prompts and preserves mode 0600. Single-line special-character passwords are stored as data, shell-quoted for private temporary input and SQL-escaped for APEX validation. Control characters/newlines are rejected, and Oracle database account passwords cannot contain a double quote. The cache does not impose the initializer’s generated-default character set on manual values. ORACLE_PASSWORD is the SYSTEM value; SYS_PASSWORD retains the separate SYS value. The image initially sets SYS and SYSTEM to the same generated default. ORDS_PASSWORD is the APEX_LISTENER value; APEX_REST_PUBLIC_USER_PASSWORD independently retains the other REST account value. ORDS_PUBLIC_USER_PASSWORD independently retains the ORDS runtime pool account value supplied to native ords install --proxy-user. The native APEX and ORDS installers initially give all three accounts the same generated default. Updating this cache does not update ORDS’s native connection wallet. Each account can then be updated independently without discarding the other account’s current value. Verification authenticates every cached platform account, including SYS through its published service as SYSDBA. No PDBADMIN default is claimed or generated by this installer. These are training defaults, not automatic rotation.

```bash
python3 scripts/apex-lab.py password --stack second update ORACLE_PASSWORD
python3 scripts/apex-lab.py verify --stack second
```

If verification reports a stale password, correct the cache using the actual server value and retry verification. Do not rerun initialization to repair a cache entry. `--stdin` exists for private automation input; do not put password values in command arguments or logs.

## Remove selected stacks or the whole lab

The standalone cleanup command uses native Podman removal in dependency order. Its dry-run form reports the entire validated removal plan before any deletion. Selected cleanup preserves other stacks and unrelated workloads; all cleanup deletes every owned stack in the selected lab. Every stack's database data is discarded.

```bash
bash scripts/apex-destroy.sh --stack second --dry-run
```

After reviewing that selected plan, remove only `second`:

```bash
bash scripts/apex-destroy.sh --stack second
```

Separate destructive alternative: discard **every** owned stack and its data in `foundation`, including `default`:

```bash
bash scripts/apex-destroy.sh --lab foundation --all
```

Expected: named native resources followed by `CLEANUP_PASS`. Images, home password cache and host historical evidence remain. A native failure stops the sequence; inspect the reported object before retrying. Resume the entire original removal selection (or `--all`) so the saved native identities can be checked. A different selective retry refuses and preserves the pending receipt. Foreign replacements also refuse. The receipt clears only after native absence and private-cache bookkeeping are durable. An unrelated container using a selected volume/network/secret blocks the plan before any removal.

## Recover or restart

Inspect with `list`, then use `verify` for a completed stack. If installation failed before completion, retain the cache and diagnose the last native stage. Selectively clean only that failed stack, then install it again with `--preserve-existing` so other stacks remain. Reusing an occupied selected name refuses. If all stack data is disposable, plain initialization performs the default full replacement. After replacement, recreate lesson schemas/apps and saved connections according to the lesson. If registry authentication is required, log in with native Podman's private prompt, then inspect state before choosing preservation or replacement.

The E.31 [walkthrough](sprint_E.31_increment_demo.md), [gallery](screenshots/index.html), [requirement evidence](sprint_E.31_requirements_evidence.md) and [handover](sprint_E.31_handover.md) distinguish current verification from pending work.
