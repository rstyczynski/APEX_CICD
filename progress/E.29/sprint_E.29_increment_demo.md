# E.29 demonstration and slide walkthrough

This standalone walkthrough accompanies the [19-slide editable review draft](sprint_E.29_increment_demo.pptx), [complete-source manual](sprint_E.29_user_manual.md), [switchable HTML](sprint_E.29_user_manual.html), [gallery](screenshots/index.html) and [handover](sprint_E.29_handover.md). It reports the native/Oracle execution actually performed. A live running-app demonstration and actual application captures remain pending; this file does not establish that the Product Owner attended or accepted a demonstration.

## Before presenting

Use the isolated synthetic training windows only. Preserve the qualifying application 829003 and completed data-bearing request IDs. The manual explains the single-invocation helper, connection inputs, every SQL effect/check and complete SQL source before invocation; refer to those explanations before using its commands. Native SQLcl PROJECT handles every real package/deployment. The demonstration does not wrap the whole pipeline in a script. Verify the selected Git state's native metadata against SQLcl 25.4.1.0 build 25.4.1.022.0618. Never display private inputs.

## Slide map and observed walkthrough

1. Cover: identify the execution review as a draft with browser acceptance pending.
2. Agenda: receiving page, Foundation/separate windows, preservation/handover.
3. Receiving section divider.
4. Architecture: identify Git/GitHub selection/checks, SQLcl PROJECT native artifacts/deployment and actual Oracle/APEX state. Narrow helpers support these native responsibilities.
5. Rehearse the verified CLI selection from a new clone. The slide displays the acquisition, remote, historical branch and attributed pick commands; the manual establishes inputs and inspection.
6. Open partner source 87fca0f and attributed pick 268088c in primary PR #1. Inspect title/submit-label changes alongside the actual unchanged persistence process. Manual chapters 2–3 contain the complete native Git/PR inspection. The fresh-clone CLI rehearsal matches the receiving src tree; graphical replay remains pending.
7. Open failed hosted run 47939735172 and [native refused merge](tests/blocked-merge.log), then passing 47939948631 and refreshed review. Explain job-local Oracle, secret/temp mapping, current merge candidate and strict protection. No independent-person reviewer is claimed.
8. Manual chapter 4 explains the complete generic deployment SQL, native mapping/ZIP arguments and real baseline/page install. Show [installed before](tests/qualified-before.log) and [after](tests/qualified-after.log) metadata. These establish installed labels only. Once UI access returns, capture the real controlled before/after journey, submit once through Save partner greeting and verify exact Hello E29 World review after refreshing history. Record new greeting ID/count. The [gallery](screenshots/index.html) currently records this missing evidence.
9. Foundation/separate-window section divider.
10. Explain the rejected caller-only characterization and corrected actual Foundation expansion. Preserve its failure evidence; do not claim it qualified the inherited PBI-050 requirement.
11. Manual chapter 5 displays complete baseline/API-absence, preservation, actual Foundation schema/API/backfill and legacy traffic SQL before native invocation. Show the real absent-new-API observation, then Foundation2 with both consumers1.1 and 84 matching representations. Explain the new JSON details and typed template contract. The 829002 characterization is explicitly excluded from acceptance.
12. Explain the complete native deployment SQL, mapping and ZIP positional inputs before using the manual's full single-invocation commands.
13. Manual chapter 6 displays complete Hello maintenance, traffic, interruption, recovery, native deployment and mixed-version assertion SQL. Show old-state rollback and the 100 recovery writes; the separate 40-call series spans actual native apply (8 maintenance /32 active). Those are measured finite samples, not a production availability guarantee.
14. Show [mixed-version calls](tests/qualified-mixed-version.log): actual Hello2 template and World1.1 legacy both write/read. Then show [distinct typed-parameter proof](tests/qualified-typed-params.log), Hola Mundo and unknown-template refusal with no write.
15. Manual chapter 7 contains the complete World-specific inputs, not an instruction to invent substitutions. Show World interruption/recovery, 100 unaffected Hello writes and the 40 native-overlap calls (16 maintenance /24 active). Native World input comes from the independently released partner artifact.
16. Preservation/handover section divider.
17. Manual chapter 8 includes the complete final equality/readback/duplicate-refusal SQL. Show final 369 history /369 details /368 successful request IDs, full original rows/configuration equality and both active callers2.0. Then show zero-change native repeat and unchanged read-only counts. Do not rerun the write-bearing final assertion on the preserved target.
18. State the actual UI blocker and [exact continuation](sprint_E.29_remaining_requirements.md). Actual UI captures, graphical route, both published modes/gallery navigation and live running-app demonstration remain pending. The slide's text is not a substitute screenshot.
19. Questions: identify app829003 and the exact page/Foundation/Hello/World input tags. Open the requirement checklist, evidence inventory and chat archive if details are requested. Record real feedback only when received.
## Inspection and presentation limits

The 19 Artifact Tool PNG renders were inspected at their 1280×720 presentation size. Package/layout/font/import validation passes in [receipt](tests/deck-validation-review-v2.json); Courier is used for editable code/identity listings, native bullets for parallel items, shared layout slots for recurring roles and one native page number per body slide. E.28 supplied only the plain technical deck style. Actual PowerPoint application rendering and shared-master UI editing were unavailable with the desktop failure and are not claimed. Replace the explicit capture-gap slides with legible real application images after execution, update this map if slides change, then rerender and inspect all slides.

## Complete end-to-end operating sequence

# Transfer and run the Hello/World partner update

**Execution draft: browser and graphical walkthrough evidence remains pending.** This lesson continues the [E.28 receiving-PR manual](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e28/) and the [E.27/E.27.1 transfer lesson](https://rstyczynski.github.io/APEX_CICD/repo_interchange/). It carries the real project [Hello/World application](../../apex/f810001/install.sql) through a partner page transfer, native receiving release and separate Hello/World migration windows. [PBI-129](../../BACKLOG.md#pbi-129-replay-the-foundation-migration-across-partner-repositories) and [PLAN E.29](../../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) own acceptance. [Design](sprint_E.29_design.md) owns implementation choices. [Tests](sprint_E.29_tests.md) and [requirements](sprint_E.29_requirements_evidence.md) distinguish real observations from pending work.

Switch between [CLI](sprint_E.29_user_manual.html?mode=cli) and [VS Code](sprint_E.29_user_manual.html?mode=vscode) at shared checkpoints. Use the [demonstration](sprint_E.29_increment_demo.md), [handover](sprint_E.29_handover.md), [screenshot gallery](screenshots/index.html) and [chat archive](chat/index.html). The gallery currently records capture gaps. No mock application image or earlier sprint screenshot qualifies an E.29 action. VS Code instructions below describe the intended graphical route; this session has not executed them while window access is unavailable.

## 1. Prepare the exact application and toolchain

The receiver is [APEX_CICD_E.29](https://github.com/rstyczynski/APEX_CICD_E.29); the partner is [APEX_CICD_E.29_Foundation_2x](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x). Both are public synthetic training repositories. Progress stays in APEX_CICD. The E.28 handoff was 1.x main `0dc0cacedfc8e866f3137202046385497d8f244b` and 2.x main `9971d53829dc527239db8087344ea24dde02a0cc`. The new native source derives from the actual root app/schema, rather than relabeling E.28's plain SQL fixture as a deployed APEX app.

This replay uses the prepared Oracle 23.26.3/APEX 24.2 host, Java 21 and qualified SQLcl **25.4.1.0, build 25.4.1.022.0618**. The selected Git state's `.dbtools/project.config.json` must agree with the executing release. Read the actual release/build before every native operation. A newer executable or manually edited version field does not qualify it. [Oracle PROJECT documentation](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/project.html) defines native export, stage, verify, release, packaging and deployment. Use slashless staging branches because this pinned client has an observed slash-path verification defect.

The original app's E1 release-authority initialization hook and VERIFIER-only restriction were removed only in the isolated copy. The task owns E29_AUTHOR, target E29_QUALIFIED and app 829003 in the existing E1_DEV_C workspace. Earlier installations remain intact. The original app's displayed build label, whole PROJECT artifact version and independently installed component contract versions are separate identities. Inspect the component registry for Hello/World 1.1.0 or 2.0.0.

### Explain the single-invocation helper

`sprint-work/E.29/native.py` performs one visible SQLcl invocation. It verifies the pinned executable and native metadata, reads transient role credentials from the operator-supplied `E29_TRANSIENT_INPUT` outside the checkout, creates a private temporary script/home, connects the selected role, runs the displayed SQL and saves redacted stdout/stderr. Native error diagnostics, nonzero summaries and timeouts refuse acceptance even when SQLcl itself exits zero. It removes its temporary files. It does not sequence a release or replace SQLcl PROJECT. Positional `--sql-argument` values go to SQLcl's native script parameters. The prepared host's transient file is not a new-host provisioning guide or production credential store. GitHub jobs use declared repository secrets and RUNNER_TEMP instead.

Set `E29_TRANSIENT_INPUT` to the operator-provided private task input, and `E29_MAPPING` to the nonsecret native mapping file for the isolated target. Do not copy passwords into commands, screenshots, logs or this repository. A fresh migration replay requires a fresh owned baseline target; the state checks intentionally reject rerunning a completed cutover on the existing migrated target. Preserve the current target for inspection.

::: {.cli}

### Acquire disposable review clones

Run in the APEX_CICD progress checkout. These commands create new scratch clones without resetting a public main or an existing working tree.

```bash
E29_PROGRESS=$(git rev-parse --show-toplevel)
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-lesson.XXXXXX")
git clone https://github.com/rstyczynski/APEX_CICD_E.29.git "$E29_WORK/1x"
git clone https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git "$E29_WORK/2x"
code "$E29_WORK/1x"
```

The native invocations below assume you remain at `E29_PROGRESS`; `E29_WORK/1x` and `2x` select the reviewed application checkout. The `code` command and GitHub CLI must be available. Existing task execution used the same repositories in disposable local clones; fresh local review clones do not reproduce database provisioning.

:::

::: {.vscode}

### Open isolated training windows

Use **Git: Clone** for each URL above and a new exercise folder. Open the receiving clone in a new VS Code window. Install/use Git Graph and the GitHub Pull Requests extension where required. Keep only the synthetic training repository visible, close unrelated editors and inspect the window before capture. The `code` command is the documented file/folder viewer. This graphical route still needs actual execution and captures in E.29.

:::

**Checkpoint:** source capture and delivery use the selected state's qualified native client. Fetching a partner history changes no target application.

## 2. Select the actual Home-page change

Source 2.x commit `87fca0f` changes the Home title to **Hello/World - partner update** and the submit control from **Create greeting** to **Save partner greeting**. The classic source and readable YAML change together. The underlying Save greeting snapshot PL/SQL process still calls `lab_runtime.record_greeting` and writes the actual immutable Greeting history. Review that process, rather than assuming a button-label change proves persistence.

::: {.cli}

### Replay selection from the recorded receiving main

The sprint PR has already merged. This local replay starts at the historical receiving main baseline `263e004` and creates a separate exercise branch. It does not reset or republish main.

```bash
git -C "$E29_WORK/1x" remote add partner https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git
git -C "$E29_WORK/1x" fetch partner main
git -C "$E29_WORK/1x" switch -c rehearse-page 263e004
git -C "$E29_WORK/1x" cherry-pick -x 87fca0f
git -C "$E29_WORK/1x" diff 263e004 HEAD -- src
git -C "$E29_WORK/1x" log -1 --format=full
```

:::

::: {.vscode}

### Select the same source in Git Graph

Add the 2.x repository as remote **partner** and fetch its main. Locate the historical receiving main `263e004`, create/check out a new **rehearse-page** branch, then select partner commit **87fca0f**. Choose **Cherry Pick**, enable **Record Origin**, leave **No Commit** unchecked and confirm. Inspect both changed source files, including the unchanged persistence process around the changed button. Do not publish a second copy of the already merged sprint PR.

:::

**Checkpoint:** the real attributed receiving pick is `268088c`. [Receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1) contains the selected Home change and native receiving delivery corrections. The source trailer and [review receipt](tests/page-pr-reviewed.json) identify the source, base, head and tested candidate. A local replay establishes selection only.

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

Open [PR #1](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1) from the GitHub Pull Requests view. Inspect **Commits**, **Files changed**, the developer scenarios and refreshed maintainer review. In **Checks**, inspect the native log's tested candidate and client/build. Return to the merge area and compare the retained failed and recovered states. Current green checks cannot reconstruct the missing graphical capture of the earlier refusal.

:::

**Checkpoint:** run **47939735172** failed because native filter verification had no database connection. GitHub refused the merge on this same PR. The corrected connection and native mapping candidate passed **47939948631**, then review refreshed before merge. [Refused merge](tests/blocked-merge.log), [review](tests/page-review.md), [failed run](tests/hosted-47939735172.log) and [corrected run](tests/hosted-47939948631.log) preserve the observations. The mapping fix makes the modifiable native installer consume DEFAULTS_FILE, following [Oracle's target-mapping procedure](https://www.oracle.com/a/tech/docs/apex-lifecycle-management-v3.pdf). The source merged first; [PR #2](https://github.com/rstyczynski/APEX_CICD_E.29/pull/2) then froze native release metadata on main.

## 4. Deploy the reviewed page and verify its greeting

The unchanged-page baseline is partner release **v1.1.3**, artifact **e29-1.1.3.zip**. The receiving page is main tag **v1.2.0**, artifact **e29-1.2.0.zip**. [Before artifact](tests/qualified-baseline-artifact.json) and [page artifact](tests/page-artifact.json) verify their complete native dist inventories/bytes against their immutable source commits. The package versions differ from component contracts. Both initial component contracts are 1.1.0.

::: {.cli}

### Acquire the frozen artifacts

```bash
git -C "$E29_WORK/1x" switch --detach v1.2.0
git -C "$E29_WORK/2x" switch --detach v1.1.3
mkdir -p "$E29_WORK/1x/artifact" "$E29_WORK/2x/artifact"
gh release download v1.2.0 --repo rstyczynski/APEX_CICD_E.29 --dir "$E29_WORK/1x/artifact"
gh release download v1.1.3 --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$E29_WORK/2x/artifact"
```

Read SOURCE_SHA and verify SHA256SUMS in each artifact folder. Native packaging stays in PROJECT, rather than rebuilding an archive with a shell tar/zip command.

:::

::: {.vscode}

### Inspect the exact tag and artifact

In Git Graph inspect/check out tag **v1.2.0** in 1.x and **v1.1.3** in 2.x. Follow the repository's **Releases** link, download its native ZIP, SOURCE_SHA and SHA256SUMS into that clone's artifact folder, and compare the source SHA with the tag's commit. Use VS Code's Explorer to inspect the recorded artifact receipt. Native SQLcl operations below still require SQLcl; VS Code does not replace that tool. Its integrated terminal is an explicit CLI boundary, and any claimed graphical-only replay must disclose it.

:::

### Explain native deployment before invoking it

The complete generic deployment SQL is shown below. SQLcl substitutes its two native script arguments: the mapping path and native ZIP path. The native installer reads the mapping with its declared Liquibase defaults-file option; native APEX_APPLICATION_INSTALL performs workspace/schema/application/alias remapping. PROJECT owns extraction, changelog execution and packaging semantics. The script does not reset data or manually execute migration fragments. Stop on failure and inspect the native log and actual target. An apparently successful migration log did not qualify the first unmapped target, so the independent inventory is required.

```sql
set define on
-- Positional parameters are supplied by the single SQLcl invocation.
define DEFAULTS_FILE = '&1'
project deploy -file &2
```

::: {.cli}

### Deploy the baseline only on the prepared replay target

The operator supplies E29_MAPPING and transient connection inputs. A new-host or fresh-target setup is outside the already prepared host's demonstrated coverage. These are native operations with real effects; inspect state before replaying them on an already migrated installation.

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/before-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/e29-1.1.3.zip
```

Open the target before updating it. Then deploy the selected receiving page:

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/native-deploy.sql "$E29_WORK/page-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/e29-1.2.0.zip
```

:::

::: {.vscode}

### Run native deployment without concealing its boundary

Inspect the complete SQL above in VS Code. In the isolated integrated terminal, run the same single-invocation native command with the selected tag, mapping and ZIP. Keep credentials outside the checkout and never display the private input file. Inspect the native log in an editor, then open the actual target application in a dedicated browser window. This terminal step remains a SQLcl operation.

:::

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
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/prepare-browser-choices.sql "$E29_WORK/browser-choices.log" --role target
```

### Shared browser checkpoint — still unverified in this session

Open the target [Home page](http://127.0.0.1:8080/ords/f?p=829003:1), authenticate with the operator-provided existing workspace user, and capture the browser viewport alone. Before deployment the control is **Create greeting**. After deployment verify **Hello/World - partner update** and **Save partner greeting**. Select the synthetic choices **Hello E29** and **World review**, submit once, and inspect the success message. Open **Greeting history**, refresh it and verify exact text **Hello E29 World review**. Record the new greeting ID and compare the matching-row count before/after, expecting one new persisted row for that successful submission. Do not submit a second time merely to refresh history.

The native [before inventory](tests/qualified-before.log) and [after inventory](tests/qualified-after.log) establish installed metadata and retained history, not browser rendering or submission. HTTP reaches the real login page, but authenticated browser behavior remains unverified. Any later controlled before/after replay must be labeled with its actual execution time and state, rather than presented as a screenshot of the first deployment.

## 5. Preserve the baseline and upgrade the real Foundation

The [E.14 journey](../E.14/sprint_E.14_increment_demo.md) supplied the separate-window/recovery scenario. E.29 uses the actual app schema and independently produced native releases. The bridge's legacy and template paths call the actual lab_runtime persistence API, retain configuration and identify successful consumer requests. Per-consumer maintenance rejects the migrating consumer while the other can write and read back committed greetings. The finite workload below is an experiment, not an unlimited availability guarantee or production fencing qualification.

### Establish the actual 1.1 contract boundary

The accepted baseline is the corrected partner **v1.1.3**. The first 1.1.2/target-829002 migration attempt only characterized caller switches and did not perform the inherited Foundation schema/API transition. It cannot qualify R29-3/4. The corrected target 829003 starts with a real arbitrary-text legacy overload and no Foundation 2 schema/template implementation. The complete baseline bridge is:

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
   v:=lab_runtime.record_greeting;
  else
   lab_runtime.assert_ready;
   if length(explicit_message)>261 or trim(explicit_message) is null then raise_application_error(-20204,'invalid legacy text'); end if;
   select e.entry_id,e.entry_text,c.prefix into hi,ht,hp from hello_entries e join hello_config c on c.default_entry_id=e.entry_id where c.config_id=1 and e.active='Y';
   select e.entry_id,e.entry_text,c.prefix into wi,wt,wp from world_entries e join world_config c on c.default_entry_id=e.entry_id where c.config_id=1 and e.active='Y';
   v:=explicit_message;
   insert into greeting_history(hello_entry_id,world_entry_id,hello_text,world_text,hello_prefix,world_prefix,greeting_text,actor)
    values(hi,wi,ht,wt,hp,wp,v,actor_name);
  end if;
  select max(greeting_id) into gid from greeting_history;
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
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-baseline-observe.sql "$E29_WORK/legacy-boundary.log" --role target
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-api-absence.sql "$E29_WORK/new-contract-absence.log" --role target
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
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/preserve-before-migration.sql "$E29_WORK/preserved-baseline.log" --role target
```

The actual capture retained four original rows and both default configurations: [execution record](tests/qualified-preserve-before.log). Source and target application IDs, installed contracts and native ZIP identities must agree with the selected experiment before continuing.

### Explain the native Foundation 2 expansion

Partner tag **v2.0.1**, **e29-foundation-2.0.1.zip**, supplies the actual Foundation 2 schema and API. Its [artifact receipt](tests/foundation-artifact.json) matches every native dist file and byte to the tag. Full changed-source verification precedes freezing against the previous baseline; frozen structure/snapshot validation uses the recorded accepted-source branch. These corrective experimental tags live on disclosed branches of the same named partner repository. The page receiving PR still targets main, and the independent Hello/World releases retain their reviewed main lineage.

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
  v:=lab_runtime.record_greeting(hi,wi);
  select max(greeting_id) into gid from greeting_history;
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

::: {.cli}

### Deliver the schema/API transition through PROJECT

```bash
git -C "$E29_WORK/2x" switch --detach v2.0.1
mkdir -p "$E29_WORK/2x/artifact/foundation"
gh release download v2.0.1 --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$E29_WORK/2x/artifact/foundation"
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-foundation-traffic.sql "$E29_WORK/foundation-legacy-traffic.log" --role target &
E29_TRAFFIC_PID=$!
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/foundation-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/foundation/e29-foundation-2.0.1.zip
wait "$E29_TRAFFIC_PID"
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-foundation-observe.sql "$E29_WORK/foundation-observe.log" --role target
```

:::

::: {.vscode}

### Inspect the real schema and contract change

Inspect partner tag **v2.0.1** in Git Graph and open its native table, trigger, package and custom-backfill files in Explorer. Compare the new JSON representation and typed API to the earlier 1.1.3 source. Download/verify the selected artifact, then execute the same explicit native SQLcl operations in the isolated integrated terminal. Read the actual legacy traffic and equality observation. The graphical view still requires execution and application-window captures.

:::

**Checkpoint:** [actual qualification](tests/qualified-foundation-observe.log) shows Foundation 2.0.0, both consumers still 1.1.0, 84 matching greeting/representation rows and all 80 legacy requests. The native update summary describes only the selected artifact's changelog inventory. It is not a complete count of the compound target's already applied inputs. No direct SQL substitutes for PROJECT deployment, and no new technology or custom deployment control plane is used.

## 6. Migrate Hello while World remains active

The 1.x native **v2.0.0** release supplies Hello's template-API procedure and guarded cutover DML. Its source first enters main through [PR #3](https://github.com/rstyczynski/APEX_CICD_E.29/pull/3), then [PR #4](https://github.com/rstyczynski/APEX_CICD_E.29/pull/4) records the native release. A premature branch-only release failed final source-diff verification and was rejected. Removing one generated terminal blank line fixed a separate whitespace check, followed by fresh local/hosted native verification. Neither failure is counted as a pass.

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

::: {.cli}

### Execute the Hello sequence visibly

Download the native 1.x v2.0.0 release into its own folder so its SOURCE_SHA/SHA256SUMS do not overwrite the page release's records. Inspect both before continuing. The exact native deployment SQL is in chapter 4. Use a fresh baseline target, not the already completed target.

```bash
git -C "$E29_WORK/1x" switch --detach v2.0.0
mkdir -p "$E29_WORK/1x/artifact/hello"
gh release download v2.0.0 --repo rstyczynski/APEX_CICD_E.29 --dir "$E29_WORK/1x/artifact/hello"
```

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/hello-window-start.sql "$E29_WORK/hello-start.log" --role target
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/traffic-during-hello.sql "$E29_WORK/world-traffic.log" --role target &
E29_TRAFFIC_PID=$!
```

Run the interruption in its separate child invocation, require its expected marker, then run recovery verification:

```bash
if python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/hello-interrupt.sql "$E29_WORK/hello-interruption.log" --role target; then
  printf 'Unexpected successful interruption command\n'
  false
else
  rg --fixed-strings E29_EXPECTED_HELLO_INTERRUPTION "$E29_WORK/hello-interruption.log"
fi
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/hello-recovery.sql "$E29_WORK/hello-recovery.log" --role target
wait "$E29_TRAFFIC_PID"
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/traffic-native-hello.sql "$E29_WORK/world-native-traffic.log" --role target &
E29_TRAFFIC_PID=$!
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/native-deploy.sql "$E29_WORK/hello-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/hello/e29-hello-2.0.0.zip
wait "$E29_TRAFFIC_PID"
```

:::

::: {.vscode}

### Follow the same window and native operations

Open each SQL file in the isolated editor before running it. Use the integrated terminal for the explicit native start, separate traffic connection, interrupted child, recovery check and PROJECT deploy above. Inspect the version/journal results and time-stamped World readbacks in separate editor tabs. Keep the actual application visible in its dedicated browser window for the shared checkpoint. Do not describe a CLI terminal invocation as an unperformed graphical SQLcl control.

:::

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
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/mixed-version.sql "$E29_WORK/mixed-version.log" --role target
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
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-typed-params.sql "$E29_WORK/structured-parameters.log" --role target
```

## 7. Migrate World while Hello remains active

The partner's independently produced **v2.0.0** supplies **e29-world-2.0.0.zip**, with its own immutable [artifact receipt](tests/world-artifact.json). It shares the accepted baseline history, so native changesets do not recreate or overwrite existing data. World changes to the template API while Hello's earlier installed release remains in place. Record both input repositories and hashes; identical version strings do not mean identical archives.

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

::: {.cli}

### Execute the second native window

Select/download the independently produced World input, then run its displayed SQL in the same order. Keep the traffic in its own connection. Both tags say v2.0.0, so verify the repository, archive name and SOURCE_SHA before invoking PROJECT.

```bash
git -C "$E29_WORK/2x" switch --detach v2.0.0
mkdir -p "$E29_WORK/2x/artifact/world"
gh release download v2.0.0 --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$E29_WORK/2x/artifact/world"
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/world-window-start.sql "$E29_WORK/world-start.log" --role target
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/traffic-during-world.sql "$E29_WORK/hello-traffic.log" --role target &
E29_TRAFFIC_PID=$!
if python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/world-interrupt.sql "$E29_WORK/world-interruption.log" --role target; then
  printf 'Unexpected successful interruption command\n'
  false
else
  rg --fixed-strings E29_EXPECTED_WORLD_INTERRUPTION "$E29_WORK/world-interruption.log"
fi
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/world-recovery.sql "$E29_WORK/world-recovery.log" --role target
wait "$E29_TRAFFIC_PID"
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/traffic-native-world.sql "$E29_WORK/hello-native-traffic.log" --role target &
E29_TRAFFIC_PID=$!
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/world-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/world/e29-world-2.0.0.zip
wait "$E29_TRAFFIC_PID"
```

:::

::: {.vscode}

### Inspect independent World delivery

Open the partner v2.0.0 tag and its native distribution in the second training window. Inspect the actual World procedure and cutover SQL. Execute the explicit SQLcl operations through the same terminal boundary. Compare the installed Hello source/state before and after World's deployment, then inspect the actual app's component versions and retained history. Preserve captures of the actual intermediate and recovered states, rather than substituting an empty editor or terminal for application evidence.

:::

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
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/qualified-final-preservation.sql "$E29_WORK/final-preservation.log" --role target
```

Require E29_EXACTLY_ONCE_PRESERVED_HISTORY_CONFIGURATION_PASS. Stop and diagnose any missing marker or mismatch before claiming the migration succeeded.

The [test record](sprint_E.29_tests.md), [requirement checklist](sprint_E.29_requirements_evidence.md), [handover](sprint_E.29_handover.md) and [archive](chat/index.html) retain actual observations and gaps. Native installed metadata and successful SQL consumers do not establish the missing browser submission or graphical instruction execution. [Gallery](screenshots/index.html) preserves those gaps explicitly until real captures exist.

Continue to the [E.30 preparation lesson](https://rstyczynski.github.io/APEX_CICD/training/e30/) with the receiving main/tag/artifact and both independent component releases recorded in the handover. E.30 owns its branch/promotion workflow; this lesson does not activate that sprint or qualify production readiness.
