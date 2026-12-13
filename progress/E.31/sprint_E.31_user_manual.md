# Install or replace a Foundation Podman stack

Status: post-closure installer/deletion behavior remains untested at the Product Owner’s request. The offline cached-summary command was executed only to create the requested HTML document; it contacted no engine or database. The Product Owner subsequently reported success and supplied the Podman Desktop observations below. Earlier formal qualification applies to its recorded source revision. E.31 / PBI-136.

Version 1.1.0. [Changes and verification scope](manual-version-history.md).

## What the installer does

Use this platform installer from an APEX_CICD checkout on the qualified Apple Silicon macOS Podman host. It installs the requested catalog release through the existing Oracle SQL*Plus/APEX and ORDS installers. Oracle Free 23.26.3 supports APEX 24.2 with ORDS 25.3, or qualified APEX 26.1 with ORDS 26.1.1. APEX 24.1 failed installation validation and is excluded from new initialization. The catalog pins image digests and APEX archive SHA-256 values. An unsupported request fails before cleanup. Additional releases require a reviewed catalog change and actual qualification.

**Initialization creates the selected stack only when its native resources are absent.** If the selected stack already exists, including partial resources, it reports native properties and cached connection/password hints, explains `--replace`, and leaves the stack unchanged. Use `--replace` to discard and recreate only that selected stack. Other stacks remain. This is the Product Owner’s revised contract of 13 December 2026; it supersedes the earlier destructive default and removes `--preserve-existing` and `--overwrite`. Standalone cleanup deletes selected containers, database data, APEX static files, ORDS configuration, network and secret. It retains image downloads, private password cache and historical evidence. An existing-stack report does not establish ownership or readiness. Ambiguous canonical names, foreign labels or unrelated data consumers still cause refusal before replacement cleanup.

Prerequisites are Bash, Python 3.11 or later, Git, curl, unzip, shasum and installed Podman. Prepare the running Podman machine/connection as described below before inspecting the lab. Allow enough memory/disk for each independent database, in addition to retained workloads. This sprint qualifies the prepared apex-cicd engine with 4 CPUs, 12 GiB and a 50-GiB disk. This sprint does not establish a fresh operating-system tool installation or vendor production support. The Foundation setup wrapper reuses its existing pinned Java/SQLcl tool download function. Native PROJECT operations are outside this installer, and lesson use still requires its exact SQLcl release/build.

### Where the installation lives

On macOS, Oracle Database and ORDS run in containers inside the selected Podman machine, normally `apex-cicd`. APEX is installed into the Oracle database's `FREEPDB1` pluggable database. Persistent database files, APEX static files and ORDS configuration live in named Podman volumes managed inside that machine's disk. They are not database directories inside your APEX_CICD checkout.

For `--lab foundation --stack default`, the containers are `apex-db` and `apex-ords`; the volumes are `apex-data`, `apex-images` and `apex-ords-config`, with network `apex-net`. For `--lab foundation --stack another`, the containers are `apex-another-db` and `apex-another-ords`; its separate volumes are `apex-another-data`, `apex-another-images` and `apex-another-ords-config`, with network `apex-another-net`. Changing the stack name changes these resource names, not the Podman machine. Both stacks can run in the same machine while retaining separate database data and service ports.

The checkout holds installer source and disposable download/tool caches under `.local-apex/`. The private password cache is outside the checkout at `~/.config/apex-cicd/passwords.json` unless you select another home-directory path with `--cache`. Browser and database clients connect through the printed loopback ports; for the `another` recovery example below these are HTTP 8082 and database port 1523.

### Terminal and checkout

Use a private Bash terminal. Never enable tracing, record password retrieval or paste secret output into chat. The `code` command must be on PATH to view files. Find the checkout root first:

```bash
cd "$(git rev-parse --show-toplevel)"
code progress/E.31/
```

## Create or start the apex-cicd Podman VM

On macOS, the installation target is the **`apex-cicd` Podman VM** by default. Create or start that machine before the read-only lab inventory. First inspect the native machine list:

```bash
podman machine list
```

If `apex-cicd` is absent, the following command creates and starts it with the capacity used for this sprint's two-stack qualification: 4 CPUs, 12 GiB RAM and a 50-GiB disk. Run this creation command only when the machine does not already exist:

```bash
podman machine init --cpus 4 --memory 12288 --disk-size 50 \
  --now --update-connection=false apex-cicd
```

If `apex-cicd` already exists but is stopped, start it instead. This starts its existing VM and retains its stacks and data:

```bash
podman machine start --update-connection=false apex-cicd
```

If it is already running, skip both creation and startup. These commands leave the default Podman connection unchanged; the installer selects `apex-cicd` explicitly. Do not remove or recreate an existing machine to change its capacity. Review its native settings and retained workloads before adding another database.

The initializer can also create a missing `apex-cicd` machine automatically on macOS, or start a stopped one. Its automatic creation defaults are smaller: 4 CPUs, 6 GiB RAM and a 30-GiB disk. It does not resize an existing machine. That automatic starting configuration is not the two-stack qualification environment; use the explicit creation step above when preparing a new machine for the two-stack walkthrough. The `list` and `verify` actions require a reachable engine and do not create or start the VM.

Creating or starting the VM does not install Oracle, APEX or ORDS. Continue with the read-only inventory below, then choose the installation or preservation command for the intended stack.

## Inspect an existing lab before choosing replacement

The adapter's list action inspects native Podman labels, names and recorded ownership. It changes no Oracle/Podman resources. It may create the private cache lock/parent if absent. For an original unlabelled lab, a surviving pinned DB or ORDS container and its exact recorded mount/network/secret topology establish the legacy stack identity. Missing pieces do not require manual recreation. Names alone cannot establish ownership when no container or prior native identity record survives. Consumer protection is applied when planning removal; inventory alone does not establish that a resource can be removed.

```bash
python3 scripts/apex-lab.py list --connection apex-cicd --lab foundation
```

Expected: each selected native resource with its stack ID and `READ_ONLY_INVENTORY`. If the engine is unavailable, start its machine explicitly and retry inspection. If ownership is ambiguous, inspect the named native objects and identify the correct lab. There is no blind force option.

### Read what is inside the apex-cicd VM

These are inspection commands. They do not install, stop or delete workloads. Keep `--connection apex-cicd` on container commands so another default connection cannot change the target.

List all containers, including stopped ones, with images and published ports:

```bash
podman --connection apex-cicd ps -a \
  --format '{{.Names}}\t{{.Status}}\t{{.Image}}\t{{.Ports}}'
```

Read live per-container memory use. Include earlier sprint containers when deciding how much capacity is available; different lab names do not give them separate VM memory:

```bash
podman --connection apex-cicd stats --no-stream
```

Read VM CPU/memory/disk allocation, then actual VM free memory and filesystem space. An allocated 12-GiB VM is not a promise that 12 GiB is available to another installation:

```bash
podman machine inspect apex-cicd --format '{{json .Resources}}'
podman machine ssh apex-cicd free -h
podman machine ssh apex-cicd df -h
```

List persistent volumes and networks, and inspect the consumers of the original shared network:

```bash
podman --connection apex-cicd volume ls
podman --connection apex-cicd network ls
podman --connection apex-cicd network inspect apex-net
```

Read the native storage-usage summary. This reports usage by images, containers and volumes; use the VM's `df` output above for filesystem free space:

```bash
podman --connection apex-cicd system df
```

### Manage and inspect with Podman Desktop

Podman Desktop is an optional graphical tool for managing Podman. Select the Podman engine connected to the intended `apex-cicd` VM before inspecting or changing resources. The screenshots display the environment label `podman`; that label alone does not establish the VM name. The explicit `--connection apex-cicd` inspection commands above identify the CLI target independently.

Open **Containers** and search for the stack name. The supplied observation shows `apex-another-db` running with host port **1523**, and `apex-another-ords` running with host port **8082**. A running status does not establish SQL authentication or APEX browser readiness. Select a container to inspect its details and native logs; use its stop/start actions to manage that container when appropriate.

![Podman Desktop shows the another database and ORDS containers running on ports 1523 and 8082](screenshots/podman-desktop-containers.png)

Open **Volumes** to find persisted resources that remain after a container is removed. `apex-another-data` holds database files, `apex-another-images` holds APEX static assets, and `apex-another-ords-config` holds ORDS configuration. The shown `N/A` sizes do not establish free VM storage. Removing only a container leaves these volumes behind; deleting the data volume discards the database. Use the installer’s scoped replacement for a complete reinstall.

![Podman Desktop Volumes lists the three another stack volumes](screenshots/podman-desktop-volumes.png)

Open **Networks** to inspect `apex-another-net`. The separate `bridge` row is also visible; its presence does not make it an installer cleanup target. Deleting a network independently can leave container references pointing to a missing network. The installer enumerates already absent objects and uses guarded native force removal for its selected container when graceful removal fails.

![Podman Desktop Networks lists apex-another-net and bridge](screenshots/podman-desktop-networks.png)

These are user-supplied screenshots received on 13 December 2026 after the Product Owner reported successful installation. Capture timestamps were not supplied. Only margins and unused content were cropped; originals, crop coordinates and hashes are preserved. See the [observation and evidence limits](tests/podman-desktop-user-observation.html), [provenance](screenshots/podman-desktop-provenance.json) and [offline gallery](screenshots/index.html). They do not prove the revised summary, capacity checks or every cleanup/recovery branch.

### Capacity checks before installation

Before removing stack data or creating the database, the initializer checks native VM CPU count, Linux `MemAvailable`, free container-storage space and local download space. The admission budgets are 4 VM CPUs, 5 GiB of available installation memory, 10 GiB of VM storage and 2 GiB of checkout-filesystem space. These are implementation planning budgets, not a reservation or a guarantee against other workloads growing afterward.

Explicit `--replace` can count memory and storage that its selected owned containers/volumes will release. It does not count unrelated workloads. Creating a new selected stack counts no existing stack’s memory or data as reclaimable. Only the stack selected with `--replace` contributes replacement reclaim. File cache already represented by `MemAvailable` is not counted twice. If a pinned image is missing, the VM must have the 10-GiB storage budget available now: future volume removal cannot supply space for an image pull that precedes cleanup. Measurements repeat after image downloads, before cleanup; available memory is checked again immediately before the ORDS Java installer, which requires 2 GiB of headroom then.

Expected admission output is `PREFLIGHT ...` followed by `PREFLIGHT_PASS`. A refusal names the limiting resource, the available/reclaimable amounts and the required budget, before stack cleanup starts. Inspect the VM using the commands above. Choose which workloads may be stopped or increase native VM capacity through Podman; the installer does not stop unrelated workloads or resize the VM automatically. Creating an additional stack is not a workaround for insufficient memory: retaining more databases increases total demand.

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

The following command creates the default stack if absent, or reports it without reinstalling when it already exists. Defaults are database 23.26.3, APEX 24.2, stack default, database port 1521 and HTTP port 8080. The private cache defaults to `~/.config/apex-cicd/passwords.json` with parent mode 0700 and file mode 0600. It must remain outside Git and inside your home directory. A custom cache uses `--cache` consistently on every subsequent command. Cleanup marks matching records historical and retains their last cached values after native removal. Reinitializing the same connection/lab/stack ID replaces that entry with fresh defaults; the cache is not a per-generation password archive. A private canonical engine/lab lock and native-identity cleanup receipt live under `~/.config/apex-cicd/lifecycle/`; do not edit or delete a pending receipt to bypass ownership checks.

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --database-version 23.26.3 --apex-version 24.2
```

Expected final output includes `PRIVATE_PASSWORDS_OK`, actual release/build values, `APEX_TRAINING_WORKSPACE_READY`, and `STACK_READY ...` followed by the labeled `INSTANCE_SUMMARY` described below. Oracle/APEX initialization can take several minutes. Do not retry destructive initialization merely because it is still running.

If selected resources exist, expected output is `STACK_EXISTS`, the observed resource names/status/images/published ports, cached versions and the connection/password summary when available. It then tells you to use `--replace`; this informative run exits successfully without installing or cleaning the stack. Cached fields are explicitly unverified and can be stale after a failed installation or external changes. If no selected cache record exists, the report says so and does not invent passwords or derive an existing endpoint from the newly requested ports. Use the explicit replacement command below when intended. An existing partial stack is also reported without requiring ownership adoption just to view its properties.

## Keep a second stack and its own connection

Choose a different unused stack name and free ports. Other stacks are retained automatically. The initializer creates separate data/static/configuration volumes and never shares mutable APEX static files. No preservation option is needed.

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --stack second \
  --database-version 23.26.3 --apex-version 26.1 \
  --db-port 1522 --http-port 8081
```

The first stack stays at `//127.0.0.1:1521/FREEPDB1` and `http://127.0.0.1:8080/ords/`. The second is `//127.0.0.1:1522/FREEPDB1` and `http://127.0.0.1:8081/ords/`. Use the SYSTEM cache entry for the selected stack for explicit platform work. Lesson schemas and saved connections are created separately by each lesson; a removed stack invalidates their saved endpoints and data.

## Overwrite one named stack while keeping the others

Without `--replace`, an existing selected stack is reported and left unchanged. With `--replace`, the initializer discards and reinstalls only the selected `--stack`, keeping other stacks. The old `--preserve-existing` and `--overwrite` options are removed and rejected; they are not aliases for destructive behavior.

The same native installer described above performs replacement after ownership, consumer, capacity and port checks. Run this only when discarding `another`’s existing data is intentional:

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --replace --stack another \
  --database-version 23.26.3 --apex-version 24.2 \
  --db-port 1523 --http-port 8082
```

This deletes `another`’s existing database data; it is not a data-preserving upgrade. Other stacks are not cleanup targets. An incomplete unrelated original stack does not block this selected operation. To discard every owned stack, use the separate explicit `apex-destroy.sh --all` cleanup procedure; initialization no longer performs all-stack deletion implicitly. A pending cleanup for a different selection must first be resumed through its original complete cleanup selection.

## Partial external deletion and cleanup enumeration

If you deleted some original containers, volumes or secrets manually, the installer inspects what remains through native Podman. Selected `--replace` can recognize a partial legacy installation from a surviving pinned container's native topology; it removes the remaining owned pieces and does not require the missing ones to be recreated. Unlabelled orphan resources with no surviving ownership proof still refuse rather than being adopted by name.

Cleanup enumerates each expected resource. `DELETED` means native removal completed and absence was checked. `ALREADY ABSENT` means that piece was not present when cleanup reached it: it may have been deleted outside this run or never created by an earlier failed installation. `RETAINED` identifies a validated shared network still used by unrelated containers. Dry runs use `WOULD REMOVE` instead of deleting existing objects. Example output labels:

```text
ALREADY ABSENT container apex-ords (removed outside this cleanup or never created; no action).
REMOVE container apex-db
DELETED container apex-db
RETAINED network apex-net (shared network; unrelated consumers preserved).
```

These are explanatory examples, not a claim that this correction has been executed. A changed native identity or unexpected foreign resource still stops cleanup. No password value is printed.

If native stop or ordinary removal fails, for example because a container still references a network deleted outside the installer, cleanup rechecks the selected container's immutable native identity and attempts native force-removal for that ID. It prints `FORCE REMOVE` with the native failure category, checks that the container is absent, then reports `DELETED` and continues. This fallback applies only to the already approved container-removal selection; named volumes are handled separately through the normal guarded cleanup. If force-removal also fails, the script stops and retains its cleanup receipt for retry. You do not need to issue a separate manual kill command.

The resource inventory is read live. Download archives in `.local-apex/` are caches; the private home cache stores passwords, and the home lifecycle files store locks and cleanup/native identity evidence. They are not a cached container inventory. Removing download caches does not repair partial stack deletion.

## Read the connection and password summary

After successful native verification, installation and the separate `verify` action print `INSTANCE_SUMMARY`. An existing-stack informative run also prints this summary when a cache record is available, explicitly labeling its cached values as not live-verified. It identifies the same private file/record without claiming readiness. The summary identifies the selected connection/lab/stack. Ports come from that instance’s record, including nondefault ports. For `apex-cicd/foundation/another` installed on ports 1523 and 8082, the summary identifies:

- **Browser/HTTP:** `http://127.0.0.1:8082/ords/`
- **Database connection for SQLcl or SQL*Plus:** `//127.0.0.1:1523/FREEPDB1`
- **Password file:** `~/.config/apex-cicd/passwords.json` by default, printed as its resolved absolute path; a custom `--cache` path is printed instead when selected.
- **Password record:** `stacks['apex-cicd/foundation/another'].passwords` inside that private file.

Port **1523** is the Oracle Net database listener. Sending an HTTP request with curl to it can return `Empty reply from server`; that is a protocol mismatch and does not diagnose APEX installation. Open the **8082** URL in a browser for APEX. Use the database connection address in SQLcl or SQL*Plus; enter the password privately when prompted.

The summary lists copyable password-retrieval commands for the selected instance with its explicit connection, lab, stack and cache. It never prints password values. ADMIN in INTERNAL uses `APEX_ADMIN_PASSWORD`; LAB_USER in E1_DEV_C uses `LAB_USER` when the workspace was provisioned. SYSTEM uses `ORACLE_PASSWORD` and SYS uses `SYS_PASSWORD`. The summary also identifies the independent REST/pool account keys described in the cache section below. Repeat verification with each instance’s stack and cache selection to obtain its own summary; do not reuse another stack’s password.

The password helper below reads the selected cached ADMIN value. Run from the checkout root in a private interactive terminal, without recording or redirecting its output. Use the same `--cache` argument as installation if you chose a custom path. This command displays a secret, so exclude it from screenshots and shared logs:

```bash
python3 scripts/apex-lab.py password --connection apex-cicd \
  --lab foundation --stack another get APEX_ADMIN_PASSWORD
```

For the ordinary Foundation workspace user, the same private read selects its separate account key:

```bash
python3 scripts/apex-lab.py password --connection apex-cicd \
  --lab foundation --stack another get LAB_USER
```

Passwords are saved before native resource creation. `PASSWORDS_SAVED` prints their private file location and instance record even if native installation later fails; it is not a readiness claim. A failed or removed instance may retain historical credentials. Cleanup retains the cache; replacement of the same instance key writes fresh defaults. The offline cached-summary output and requested HTML generation were observed during document authoring. Installer and native verification/deletion behavior were not executed or tested.

## Keep or print the HTML instance page

The installer now keeps its terminal summary and also generates a standalone HTML reference page by default. It includes APEX links, Oracle Net connection details, the private password file/record and the same account labels above full copyable retrieval commands. It includes all seven Foundation accounts when the workspace is provisioned. No password values are included. Print styles and a Print / save as PDF button support keeping a paper copy; copy controls have a select-text fallback when the browser denies clipboard access. The page has no external assets or server dependency.

The terminal prints `HTML_SUMMARY`, its full local file path and an open/print file URL. By default pages live in `~/.config/apex-cicd/instance-pages/`. A custom cache places them in the `instance-pages/` sibling directory beside that cache. The filename combines the lab/stack and a stable hash of the instance/cache selection. Pages are private mode0600, under a mode0700 parent, outside Git. Saving again replaces that selected page atomically. Keep or print your own copies as needed. The generated document is a snapshot, never authoritative configuration or a password store.

New installation saves a cached-metadata page after saving generated defaults, before native installation. Successful verification refreshes it with the verification outcome and timestamp. Existing-stack reporting also saves a cached-hints page; missing-cache reports do not invent credentials or endpoint addresses. A failed install can therefore leave a useful cached page, without claiming readiness. Cleanup retains saved pages; older copies can become stale, so regenerate them after changes. A page-write warning does not roll back or restart a successful native installation.

### Regenerate the page without installing

The new summary action reads the selected private cache, prints the terminal summary and saves a fresh HTML page. It does not contact Podman or Oracle, verify live state, reinstall or remove anything. Run at an APEX_CICD checkout root. Select the same connection/lab/stack and custom `--cache` as the original installation:

```bash
python3 scripts/apex-lab.py summary --connection apex-cicd \
  --lab foundation --stack another
```

The page is explicitly labeled as cached metadata. A missing selected cache record stops this regeneration request. The page itself includes its exact regeneration command with the selected cache path.

### Disable automatic HTML generation

Add `--no-html` to `--install`, `--check`, direct `init`/`verify`, or `summary`. This skips saving HTML and retains existing pages; it does not delete them. The following offline summary invocation prints only the selected cached information without contacting the VM or writing a page:

```bash
python3 scripts/apex-lab.py summary --connection apex-cicd \
  --lab foundation --stack another --no-html
```

Tests were not run at the Product Owner’s request. The requested page for another was actually generated from cached metadata, and its print-layout document was inspected separately. Automatic creation during install/verify, the disable switch, browser copy/print controls, unavailable-cache/error/permission variants and native instance readiness are not established by that document-generation observation.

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

## Delete a stack through the setup wrapper

`--delete` and `--destroy` are equivalent aliases after `--install`. Either selects the existing guarded standalone cleanup for only `--stack` in the chosen connection/lab, rather than installing or recreating it. Database/APEX version and port options can remain on the command, but deletion does not use them. The wrapper skips client downloads. The Podman engine must already be reachable; deletion does not create/start a VM. Ownership, consumers, native identity and pending-cleanup guards still apply. Persistent database data, APEX static assets, ORDS configuration and the selected secret are removed; unrelated stacks remain. Password cache, saved HTML pages and image downloads remain. `--replace` cannot be combined with either deletion alias.

The following is the user’s selected-stack deletion form. It discards another’s persisted data and does not install it afterward:

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --stack another --database-version 23.26.3 --apex-version 24.2 \
  --db-port 1523 --http-port 8082 --delete
```

Use `--destroy` in place of `--delete` for the same operation. To inspect its removal plan without deletion, add `--dry-run`; it uses the same native ownership/consumer planning as standalone cleanup:

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --stack another --destroy --dry-run
```

These aliases have not been executed or tested. No deletion was performed while implementing them.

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

<a id="shared-network-cleanup-refusal"></a>

### Shared networks and selected replacement

The earlier installer could refuse replacement when another container used the original Foundation network:

```text
ERROR: Untargeted container uses selected network: e12-regression-db
```

This means `e12-regression-db` uses `apex-net` but is outside the cleanup selection. With `--replace`, the current initializer replaces the selected owned APEX database, ORDS container and their data/configuration/static volumes, while retaining a selected shared network and its unrelated consumers. BUG-195 introduced that network-retention behavior before the PO changed the default installation contract. A native network identity record outside the checkout permits safe reuse after interrupted replacement; a changed/foreign identity refuses. It does not disconnect or delete the other container. The Java/SQLcl archive `OK` messages preceding the old failure confirm download checks only.

The read-only inventory can still list the default stack's seven resources and finish with `READ_ONLY_INVENTORY`. That output does not establish that cleanup is safe: the other container is not a selected stack resource, and the cleanup preflight checks its dependency separately. To inspect the shared network without changing it, run:

```bash
podman --connection apex-cicd network inspect apex-net
```

To create an additional independent stack while retaining others, choose an unused name and ports; the same initializer requires no preservation flag. This example creates `another` if unused, or reports it unchanged if any of its selected resources already exist:

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --stack another \
  --database-version 23.26.3 --apex-version 24.2 \
  --db-port 1523 --http-port 8082
```

For an intentional reinstall, add `--replace` to that command. Replacement ownership/identity checks still protect foreign resources and unrelated data consumers.

Standalone cleanup still refuses removal of a network used by an untargeted container. An untargeted consumer of a selected data volume or secret also continues to block replacement: that data/access cannot safely be discarded. Do not delete the other workload or force-remove shared data to bypass a refusal.

### Native failure and out-of-memory diagnostics

`NATIVE_STAGE` identifies database startup, APEX extraction/installation/configuration, ORDS installation, service startup or verification. A failure includes its stage and native exit code. For ORDS installation, the initializer consults Podman events even when the temporary installer container was automatically removed, then correlates its exact container ID with the VM kernel's OOM record. Matching evidence produces `VM OUT OF MEMORY`; exit 137 without matching evidence is reported as SIGKILL with OOM unconfirmed. Permission or diagnostic-access failures are stated rather than guessed.

The observed failure on 2026-12-13 was exit 137 in `apex-another-ords-install`; the kernel killed Java in that same container while multiple Oracle databases shared the 12-GiB VM. Inspect memory and containers before retrying. Partial resources and private cached defaults remain for diagnosis. A normal rerun reports the partial installation unchanged; rerun with `--replace` to recreate only that selected owned stack after resolving capacity.

### Interrupted installation and restart

If the error lists `volume apex-another-data`, it identifies a **persistent Podman volume**, not a container. The volume can remain after its container is deleted and will appear in Podman Desktop's **Volumes** view rather than its Containers view. A normal installation rerun reports that existing data and leaves it unchanged; it explains that `--replace` is needed for replacement. Inspect the named object with `podman --connection apex-cicd volume inspect apex-another-data` before deciding what to keep or remove.

Inspect with `list`, or rerun installation without `--replace` to read the selected native properties and cached connection/password hints. Use `verify` for an actual readiness/authentication check. If installation failed before completion, retain the cache and diagnose the last native stage. Add `--replace` only when intentionally discarding that selected stack’s data and reinstalling it while keeping other stacks. For all-stack removal, the standalone cleanup still requires `--all`. After replacement, recreate lesson schemas/apps and saved connections according to the lesson. If registry authentication is required, log in with native Podman’s private prompt, then inspect state before choosing replacement.

[1.1.0](https://github.com/rstyczynski/APEX_CICD/blob/main/progress/E.31/manual-version-history.md#110)
