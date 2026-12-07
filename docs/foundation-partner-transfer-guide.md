# Foundation partner transfer guide

Status: Accepted by the Product Owner on 2026-12-07, together with the E.27 handover and user manual. [Closure](../progress/E.27/sprint_E.27_closure.md) records the decision and proof boundaries.

## Start with the problem

The 1.x team has fixed a greeting that contains extra spaces. Given the name ` World `, the old SQL returns `Hello  World `; the fix returns `Hello World`. We want that one fix in 2.x without copying every other change from 1.x.

Next we work in the other direction. The 2.x team adds a length limit, makes the formatter use that limit, and installs the pieces in the right order. Those three changes belong together. Its separate diagnostics change serves another purpose and stays on 2.x.

You will practice in local training copies. The commands below do not push your work to GitHub. E.27 demonstrates direct transfers on main. [E.28](../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) adds receiving pull requests. [E.29](../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) adds the running APEX page and migration. [E.30](../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases) adds feature, develop and release branches. The [approved design](../progress/E.27/sprint_E.27_design.md) owns E.27's SQL-only scope.

## The few Git terms you need

A **repository** stores files and their recorded changes. A **clone** is your local copy of that repository. We use a different local folder for 1.x and 2.x.

A **commit** is one recorded change, identified by an ID such as `1c12d62`. **main** names the line of work that each team maintains in this exercise. A **release** names a checked snapshot, such as `v2.0.0`.

A **remote** is a named address for another repository. **origin** names the repository you cloned. We add **partner** for the other team's repository. **fetch** reads its history into your local copy without applying its changes to your working files.

A **diff** shows which lines differ. **cherry-pick** applies only the commit IDs you choose to your local main. Its **-x** option records each source ID in the new receiving commit. Receiving commit IDs can differ even when the SQL change is the same.

## 1. Prepare a training area from an ordinary terminal

You need Git and GitHub CLI installed and authenticated access to both private repositories. Start a terminal anywhere. You do not need to be inside APEX_CICD for the Git lesson. Keep this terminal open for both exercises so the E27_TRAINING variable continues to name your training folder.

The first commands only check your installed Git and active GitHub account, then create an empty temporary folder. If either check fails, stop and ask the repository owner for setup/access help. This guide does not copy credentials. The last line prints where your two local copies will live.

```bash
git --version
gh api user --jq .login
E27_TRAINING=$(mktemp -d /tmp/e27-training.XXXXXX)
printf 'Training folder: %s\n' "$E27_TRAINING"
```

**Checkpoint:** You see a Git version, your GitHub login, and a new training-folder path. The temporary folder contains no previous project work.

## 2. Receive the single fix in 2.x

### Open the receiving copy

**Sender: 1.x. Receiver: 2.x.** These commands read GitHub and create only the local 2.x training copy. We start at the recorded 2.0.0 release so the original defect is still present. Git may briefly mention a detached HEAD while opening a release tag. The next command creates local main at that snapshot.

The local training identity lets someone without a configured Git identity create rehearsal commits. It applies only to this disposable clone and is not your publishing identity.

```bash
git clone --quiet --branch v2.0.0 https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git "$E27_TRAINING/foundation-2x"
git -C "$E27_TRAINING/foundation-2x" switch -c main
git -C "$E27_TRAINING/foundation-2x" config user.name 'Foundation training'
git -C "$E27_TRAINING/foundation-2x" config user.email 'foundation-training@example.invalid'
git -C "$E27_TRAINING/foundation-2x" status --short --branch
```

**Checkpoint:** The receiving copy reports `## main`, with no changed-file lines underneath. That is a clean local main. If Git reports changed files, stop before applying anything.

### Read the sender's history and compare the fix

These commands change only the local remote/history metadata. They name the sender partner, fetch its main, and compare the same SQL file at the receiving revision and selected source commit. The source commit remains available even if the sender has made later changes on main.

```bash
git -C "$E27_TRAINING/foundation-2x" remote add partner https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git
git -C "$E27_TRAINING/foundation-2x" fetch partner main
git -C "$E27_TRAINING/foundation-2x" show --stat 1c12d62
git -C "$E27_TRAINING/foundation-2x" diff HEAD 1c12d62 -- sql/format_message.sql
```

**Checkpoint:** The selected commit changes only sql/format_message.sql. The diff removes `return 'Hello '||p_name;` and adds `return 'Hello '||trim(p_name);`. The trim function removes the extra spaces. Other differences between the two repositories are not part of this fix.

### Apply that one recorded change

This command changes the receiving local SQL file and adds one local commit. It does not publish to GitHub.

```bash
git -C "$E27_TRAINING/foundation-2x" cherry-pick -x 1c12d62
git -C "$E27_TRAINING/foundation-2x" rev-list --count v2.0.0..HEAD
git -C "$E27_TRAINING/foundation-2x" diff v2.0.0..HEAD -- sql/format_message.sql
git -C "$E27_TRAINING/foundation-2x" log -1 --format=%B
```

**Checkpoint:** The count is **1**. The diff contains the trim fix, and the final message includes `cherry picked from commit 1c12d62...`. Your new receiving ID may differ from the original exercise's `3b14831`. [Actual failing assertion before the fix](../progress/E.27/tests/forward-before-red.log) and [passing assertion afterward](../progress/E.27/tests/forward-after-green.log) show what Oracle observed. The complete SQL validation section below explains how to rerun those receiving checks in the prepared lab.

## 3. Receive the related changes in 1.x

### Open the receiving copy

**Sender: 2.x. Receiver: 1.x.** Return to the same terminal. This creates a separate local 1.x copy. We start its main at `1c12d62` because 1.x already owns the whitespace fix it sent in exercise 2. No existing folder is reset or overwritten.

```bash
git clone --quiet --branch v1.1.0 https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git "$E27_TRAINING/foundation-1x"
git -C "$E27_TRAINING/foundation-1x" switch -c main 1c12d62
git -C "$E27_TRAINING/foundation-1x" config user.name 'Foundation training'
git -C "$E27_TRAINING/foundation-1x" config user.email 'foundation-training@example.invalid'
git -C "$E27_TRAINING/foundation-1x" status --short --branch
```

**Checkpoint:** You have two folders. The receiver is now foundation-1x, on a clean local main. The completed foundation-2x lesson stays in its own folder.

### Inspect what belongs together

These commands read 2.x history and compare SQL. Inspect each selected commit and the separate change that we will leave behind.

```bash
git -C "$E27_TRAINING/foundation-1x" remote add partner https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git
git -C "$E27_TRAINING/foundation-1x" fetch partner main
git -C "$E27_TRAINING/foundation-1x" diff HEAD partner/main -- sql
git -C "$E27_TRAINING/foundation-1x" show fee54cf -- sql/greeting_limit.sql
git -C "$E27_TRAINING/foundation-1x" show 83c6bfb -- sql/format_message.sql
git -C "$E27_TRAINING/foundation-1x" show a2df0c8 -- sql/install.sql
git -C "$E27_TRAINING/foundation-1x" show 874ab17 -- sql/diagnostics.sql
```

**Checkpoint:** `fee54cf` defines the limit. `83c6bfb` makes the formatter use it. `a2df0c8` installs the limit before the formatter. All three are needed for a working installation. `874ab17` adds a 2.x diagnostic, which serves a different purpose. We will not copy it or replace 1.x's line-specific API.

### Apply the prerequisites in order

This changes local 1.x SQL and adds three local commits. Each source ID is listed explicitly; the gap in the sender's history is deliberate.

```bash
git -C "$E27_TRAINING/foundation-1x" cherry-pick -x fee54cf 83c6bfb a2df0c8
git -C "$E27_TRAINING/foundation-1x" rev-list --count 1c12d62..HEAD
git -C "$E27_TRAINING/foundation-1x" diff --stat 1c12d62..HEAD
git -C "$E27_TRAINING/foundation-1x" log --reverse --format=%B 1c12d62..HEAD
test ! -f "$E27_TRAINING/foundation-1x/sql/diagnostics.sql" && printf 'PASS: diagnostics.sql was left behind\n'
```

**Checkpoint:** The count is **3**. The diff lists greeting_limit.sql, format_message.sql and install.sql. Each commit message names its source ID. You also see **PASS: diagnostics.sql was left behind**. If that message is absent, stop and inspect the receiving files before continuing.

The original receiving commits were `fbab563`, `4bd2f89` and `303ab08`. Your rehearsal IDs can differ. The [exact transfer map](../progress/E.27/tests/transfer-map.json) and [receiving diff](../progress/E.27/tests/reverse-received.diff) preserve the published exercise. Omitting the prerequisite correctly stops the SQL installation. The SQL checks below verify the complete receiving contract.

## 4. Recognize success and recover safely

You have completed the Git lesson when you can identify the sender and receiver in each exercise, show why one commit went forward and three came back, and show that diagnostics stayed on 2.x. These local history checks do not execute Oracle. The published exercise additionally passed real receiving SQL checks and independent release validation.

If cherry-pick reports a conflict, stop rather than guessing which SQL to keep. In the affected local clone, `git cherry-pick --abort` returns to the pre-transfer state. A maintainer can deliberately resolve a conflict with `git cherry-pick --continue`, then rerun the receiving checks. Do not push these historical training copies over the newer published main. For future real work, start from current receiving main, fetch again if it advances, compare and select afresh, validate, then publish normally. E.28 adds the receiving PR review step.

## Reference: receiving SQL and real validation

This section is for repeating the Oracle checks with the prepared lab operator. You can finish the local Git lesson above without a database. Full SQL qualification requires the existing APEX_CICD checkout containing this guide's verifier, authenticated GitHub CLI and the prepared apex-cicd/apex-db Podman service. GitHub Actions also validated the releases in its own disposable Oracle service. No APEX page or migration runs in E.27.

Open the existing APEX_CICD folder in VS Code, then open a terminal for that folder. Verify the starting point before any SQL command: the folder must contain tests/foundation_partners.py and progress/E.27/new_tests.manifest. An ordinary terminal elsewhere is not made into the project directory by git rev-parse. The final validation command below includes explicit checks for both files.

### Complete baseline SQL

Use Git, authenticated GitHub CLI access to both private repositories, and an isolated Oracle FREEPDB1 fixture environment. The local verified environment uses the prepared apex-cicd Podman connection and apex-db container. Its SYS boundary is laboratory-only, never a production/CI credential. GitHub Actions uses its own disposable Oracle service. No credential/settings file is stored in checkout scratch. The release workflow and tests/ci.sql show that isolated service's exact preparation.

The fixture derives its history/settings and savepoint-protected paired writes from the E.13/E.14 bridge experiment. 1.x accepts arbitrary text through legacy_write; 2.x accepts a greeting template and one name through template_write. Both preserve the original greeting and language setting. Source below is complete for the initial baseline, before invocation; same-named common files are identical on both lines.

### Common baseline: sql/tables.sql

```sql
create table history(id number primary key, message varchar2(100));
create table details(id number primary key references history(id), template varchar2(20), person varchar2(80));
create table settings(k varchar2(20) primary key,v varchar2(20));
insert into settings values('language','en');
insert into history values(0,'retained greeting');
insert into details values(0,'literal','retained greeting');
commit;
```

### Common baseline: sql/format_message.sql

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||p_name;
end;
/
```

### Common baseline: sql/save_message.sql

```sql
create or replace procedure save_message(i number,msg varchar2,t varchar2,p varchar2,fail_between boolean default false) is
begin
savepoint paired_call;
insert into history values(i,msg);
if fail_between then raise_application_error(-20101,'injected between writes'); end if;
insert into details values(i,t,p);
exception when others then rollback to paired_call; raise;
end;
/
```

### Common baseline: sql/install.sql

```sql
@@tables.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

### Common baseline: tests/common.sql

```sql
declare n number; begin
select count(*) into n from all_objects where owner=sys_context('USERENV','CURRENT_SCHEMA') and status<>'VALID';
if n<>0 then raise_application_error(-20201,'invalid objects'); end if;
if format_message('World')<>'Hello World' then raise_application_error(-20202,'render mismatch'); end if;
begin save_message(99,'test','literal','test',true); raise_application_error(-20203,'missing injected failure');
exception when others then if sqlcode<>-20101 then raise; end if; end;
commit;
select count(*) into n from history where id=99;
if n<>0 then raise_application_error(-20204,'partial row leaked'); end if;
select count(*) into n from details where id=99;
if n<>0 then raise_application_error(-20204,'partial detail leaked'); end if;
select count(*) into n from history where id=0 and message='retained greeting';
if n<>1 then raise_application_error(-20205,'baseline lost'); end if;
select count(*) into n from settings where k='language' and v='en';
if n<>1 then raise_application_error(-20206,'configuration lost'); end if;
dbms_output.put_line('COMMON_PASS'); end;
/
```

### 1.x baseline: sql/api.sql

```sql
create or replace package foundation as
procedure legacy_write(i number,msg varchar2);
end;
/
create or replace package body foundation as
procedure legacy_write(i number,msg varchar2) is begin save_message(i,msg,'literal',msg); end;
end;
/
```

### 1.x baseline: tests/contract.sql

```sql
begin foundation.legacy_write(1,'Hello World'); commit; end;
/
declare s varchar2(100); n number; begin
select message into s from history where id=1;
if s<>'Hello World' then raise_application_error(-20207,'line contract failed'); end if;
select count(*) into n from details where id=1;
if n<>1 then raise_application_error(-20208,'detail missing'); end if;
dbms_output.put_line('LINE_1_PASS'); end;
/
```

### 2.x baseline: sql/api.sql

```sql
create or replace package foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list);
end;
/
create or replace package body foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list) is begin
if t is null or t<>'greeting' or names.count<>1 or names(1) is null then raise_application_error(-20103,'template and one name required'); end if;
save_message(i,format_message(names(1)),t,names(1));
end;
end;
/
```

### 2.x baseline: tests/contract.sql

```sql
begin foundation.template_write(1,'greeting',sys.odcivarchar2list('World')); commit; end;
/
declare s varchar2(100); n number; begin
select message into s from history where id=1;
if s<>'Hello World' then raise_application_error(-20207,'line contract failed'); end if;
select count(*) into n from details where id=1;
if n<>1 then raise_application_error(-20208,'detail missing'); end if;
dbms_output.put_line('LINE_2_PASS'); end;
/
begin
begin foundation.template_write(2,'invalid',sys.odcivarchar2list('World')); raise_application_error(-20209,'invalid template accepted');
exception when others then if sqlcode<>-20103 then raise; end if; end;
end;
/
```


### Complete SQL added by the reverse transfer

### Reverse source: sql/greeting_limit.sql

```sql
create or replace function greeting_limit return number is
begin
return 80;
end;
/
```

### Reverse source: sql/format_message.sql

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/
```

### Reverse source: sql/install.sql

```sql
@@tables.sql
@@greeting_limit.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

### Reverse source: sql/diagnostics.sql — excluded

```sql
create or replace function line_diagnostic return varchar2 is
begin
return '2x-only diagnostic';
end;
/
```


### Explain the fixture execution

The small verifier downloads the four published archives, checks their SHA-256 and source IDs, compares every archived file with tagged Git, and runs each actual SQLPlus installer/common/line assertion in a fresh E27-owned schema. SQLPlus processes its own @@ includes. The helper supplies only copied-file paths and a unique schema name. It does not replace GitHub Actions or implement a second SQL engine. Fixture schemas and diagnostic logs are retained for inspection. No private credentials or saved settings are copied.

The preparation below shows the complete SQL wrapper used for the disposable CI schema; the local verifier substitutes unique schema names and copied-file paths. Its actual installer and assertion sources are shown above. The fixed E27_CI name is only for a fresh disposable service.

```sql
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
create user E27_CI no authentication quota 20m on users;
alter session set current_schema=E27_CI;
@sql/install.sql
@tests/common.sql
@tests/contract.sql
prompt E27_COMPLETE
exit
```

The transferred formatter also receives these assertions. The first runs when trimming is present; the second runs only when the length prerequisite is present.

```sql
begin
if format_message(' World ')<>'Hello World' then
raise_application_error(-20210,'whitespace regression');
end if;
end;
/
begin
begin
if format_message(rpad('x',81,'x')) is not null then
raise_application_error(-20211,'long name accepted');
end if;
exception when others then
if sqlcode<>-20106 then raise; end if;
end;
end;
/
```

Run the following only from the prepared APEX_CICD project terminal described above. The two file checks guard the test command. If either fails, the block prints “Open a terminal in the APEX_CICD folder” and does not start Oracle verification. The block returns a failure status and keeps your terminal open. The test command independently checks all four published releases and creates fresh isolated SQL fixtures. It does not publish Git changes.

```bash
if test -f tests/foundation_partners.py &&
   test -f progress/E.27/new_tests.manifest; then
  bash tests/run.sh --integration --new-only progress/E.27/new_tests.manifest
else
  printf '%s\n' 'Open a terminal in the APEX_CICD folder' >&2
  false
fi
```

**Checkpoint:** Each installed fixture prints COMMON_PASS, LINE_1_PASS or LINE_2_PASS, and E27_COMPLETE. The final runner summary is **Tests: 1; failed: 0**. That is one registered integration entry checking four releases. The original fixture rows show ID 0 = retained greeting, ID 1 = Hello World and language = en. The [actual live query](../progress/E.27/tests/live-review.log) records those values. An invalid prerequisite, error or missing pass marker is a stop condition.

## Published source identities

[APEX_CICD_E.27_Foundation_1x v1.1.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.0) uses source `f9ee14a6fb2988832142378f15c9da94e137d0cf` and archive SHA-256 `8f8d50011c0db89eff2be9b607640828c82b34f9e849a3d586efa7009a9b6a58`.

[APEX_CICD_E.27_Foundation_1x v1.1.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.1) uses source `303ab08f0ffe2b8447e635673191507d7befa430` and archive SHA-256 `6287130ae10e42667245e32c3696e916d8c654a8bc82320c5f2b8da7515aa5c8`.

[APEX_CICD_E.27_Foundation_2x v2.0.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.0) uses source `c590048f59519821a6e6a8ab02b3b39677b60840` and archive SHA-256 `741710475f87985cf8ab940753814d5ef871f055de33390e4d1db00b0e5591c8`.

[APEX_CICD_E.27_Foundation_2x v2.0.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.1) uses source `3b14831cb1b8df1e32a1b2c6e134af9f5244d2e5` and archive SHA-256 `63d3a623153a3a2e8439665ce0df7587f7981b674e106acfb839b65e4cc81e67`.

The [release inventory](../progress/E.27/tests/releases.json) is machine-readable. A3 downloads all four published archives, verifies checksums/source IDs, compares every archived file byte with its tagged Git source, then runs the actual SQLPlus installer/contracts against fresh Oracle schemas. Hosted jobs separately validate their exact revision before native GitHub release publication. The archived [1.x history](../progress/E.27/tests/foundation-1x.bundle) and [2.x history](../progress/E.27/tests/foundation-2x.bundle) preserve the Git exercise without storing credentials.

For baseline independence, peer snapshots before/after each baseline publication match exactly. The retained baseline schemas also remain unchanged. When 2.0.0 was published, 1.x had an unreleased maintenance commit ahead of its still-selected 1.1.0 release; that main SHA remained fixed throughout the publication. Independence here proves no peer update/release was required, not that every main branch is frozen forever at its initial commit.

## Native workflow and scope limits

Use the repository's manual Validate and release SQL simulation workflow to select a version. Its release job depends on the Oracle validation job and publishes the selected checked SHA, not whichever main happens to point to later. Existing baseline workflows and release URLs remain directly inspectable on GitHub. For a future maintenance release, record both repository state and intended source revision first, validate the revision, and use a new version/tag. No release overwrite or force push is part of this procedure.

The expected negative checks expose the original whitespace defect and missing prerequisite. The missing-prerequisite run correctly stopped with an O/S error; the initial matcher was corrected to recognize that output. An initial isolated regression launcher path failed preflight and was rerun with the absolute launcher path. Final ordered gates are separate from these development observations. No failed assertion was waived. The guide establishes bounded SQL-fixture transfer behavior; APEX migration, operational availability and production delivery remain outside E.27. E.28 introduces receiving PRs, E.29 runs the APEX demonstration, and E.30 introduces the full branch workflow.
