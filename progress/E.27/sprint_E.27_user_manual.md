# E.27 / E.27.1 · Selective SQL transfers {#foundation-partner-transfers}

[Open the interactive manual](sprint_E.27_user_manual.html).

The [E.27 closure](../E.27/sprint_E.27_closure.md) records acceptance of the original CLI exercise. The [E.27.1 handover](../E.27.1/sprint_E.27.1_handover.md) and [capture gallery](../E.27.1/screenshots/index.html) preserve the earlier graphical rehearsal.

Use the mode selector to read the same step in CLI or VS Code. Each direction is a standalone exercise. Clone the receiver at the start of its section, fetch the sender from GitHub as `partner`, then clean up the receiving clone before starting the other direction.

## Start with the problem

A user enters `World` with a space on each side. The old formatter adds `Hello` and a separator space, then appends the name exactly as entered. Each `␠` below represents one space.

- Input name: `␠World␠`
- Old greeting: `Hello␠␠World␠`
- Fixed greeting: `Hello␠World`

The 1.x fix calls `trim(p_name)` before appending the name. A clean input of `World` gives the same greeting in both versions. Your task is to transfer just this fix to 2.x.

Next we work in the other direction. The 2.x team adds a length limit, makes the formatter use that limit, and installs the pieces in the right order. Those three changes belong together. Its separate diagnostics change serves another purpose and stays on 2.x.

You will practice in local training copies. The commands below do not push your work to GitHub. E.27 demonstrates direct transfers on main. [E.28](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) adds receiving pull requests. [E.29](../../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) adds the running APEX page and migration. [E.30](../../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases) adds feature, develop and release branches. The [approved design](../E.27/sprint_E.27_design.md) owns E.27's SQL-only scope.

## The few Git terms you need

A **repository** stores the history of a project. The **working tree** is the set of checked-out files you can open and edit. Each exercise opens one receiving working tree.

A **remote** is a named address for a repository. In this lesson, `origin` points to the receiving repository on GitHub and `partner` points to the sending repository on GitHub.

- **Clone** creates a local repository from an existing one. It downloads history, names the source remote `origin` by default, and checks out a starting version into a new folder. Use it to create the receiver for the direction you are practicing.
- **Fetch** brings history into a repository you already have. After you add the sending GitHub repository as a remote named `partner`, fetching it updates the **remote-tracking branch** `partner/main`, your local record of the partner's `main`. You can inspect the downloaded revisions while your checked-out files and local `main` stay where they were.

Git stores the fetched history, including versioned file contents, in its internal repository storage. A **submodule** records a separate repository at a specific commit and can have its own checked-out files in a subdirectory.

A **commit** records a snapshot of your files, with a message describing the change. The original whitespace fix is one commit. Cherry-picking creates a receiving commit with the same change.

Each commit has a **hash**, an identifier calculated by Git, often displayed in shortened form such as `1c12d62`. Git calculates this value. Your receiving commit hashes can differ from the recorded results.

A **tag** gives a commit a readable name. For example, `v2.0.0` selects the exact 2.x release from which the forward exercise starts.

A **branch**, such as **main**, tracks the current commit in a line of work and advances as you add commits. A tag stays at its selected commit.

A **release** is a version published for others to use. In these repositories, each GitHub release is associated with a version tag, such as `v2.0.0`, and provides release notes and a downloadable SQL archive. The tag selects the source commit; the release makes that version available to users.

A **diff** shows which lines differ. **cherry-pick** applies only the commit IDs you choose to your local main. Its **-x** option records each source ID in the new receiving commit. Receiving commit IDs can differ even when the SQL change is the same.

![In the forward exercise, fetch updates the receiver’s local partner/main from the partner’s main on GitHub. Cherry-picking the whitespace fix creates S2 on the receiver’s local main, which started at S1.](../E.27/selective-transfer-workflow.png)

## 1. Prepare a training area

Use Bash on macOS, Linux or Git Bash on Windows, with Git and GitHub CLI installed. Both GitHub CLI and Git over HTTPS need authenticated read access to the two private repositories. If GitHub CLI is your HTTPS credential helper, `gh auth setup-git` configures Git to use your current GitHub CLI authentication. Start a terminal anywhere and keep it open for both exercises so `E27_TRAINING` continues to name your training folder.

The first commands only check your installed Git and active GitHub account, then create an empty temporary folder. If either check fails, stop and ask the repository owner for setup/access help. This guide does not copy credentials. The last line prints where each disposable receiver will be created.

```bash
git --version
gh api user --jq .login
E27_TRAINING=$(mktemp -d "${TMPDIR:-/tmp}/e27-training.XXXXXX")
printf 'Training folder: %s\n' "$E27_TRAINING"
```

**Checkpoint:** You have authenticated read access to both repositories and an empty local training directory.

## 2. Receive the single fix in 2.x

For **1.x → 2.x**, the receiver is 2.x at `v2.0.0`. The whitespace fix is already on 1.x GitHub main as `1c12d620f2263e3962493669cd31bd6c1ff5e966`.

### Clone the 2.x receiver

Use the terminal where you set `E27_TRAINING`. Clone 2.x at the release tag, create local `main` there and set a training identity for the receiving commit.

```bash
git clone --branch v2.0.0 https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git "$E27_TRAINING/foundation-2x"
cd "$E27_TRAINING/foundation-2x"
git switch -c main
git config user.name 'Foundation training'
git config user.email 'foundation-training@example.invalid'
git status --short --branch
```

**Checkpoint:** Local `main` is clean and starts at `v2.0.0`.

### Fetch 1.x and inspect the fix

```bash
git remote add partner https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git
git fetch --no-tags partner main
git fetch --no-tags partner tag training/e27/trim
git show training/e27/trim -- sql/format_message.sql
git diff HEAD training/e27/trim -- sql/format_message.sql
```

**Checkpoint:** The source patch changes the return expression from `return 'Hello '||p_name;` to `return 'Hello '||trim(p_name);`. The receiver is still at `v2.0.0`.

### Apply and verify the fix

```bash
git cherry-pick -x training/e27/trim
git rev-list --count v2.0.0..HEAD
git diff v2.0.0 HEAD -- sql
git log -1 --format=%B
```

**Checkpoint:** Local `main` is one commit ahead of `v2.0.0`. Only `sql/format_message.sql` changed. The new commit records source `1c12d62`. The [recorded failing assertion](../E.27/tests/forward-before-red.log) and [passing assertion](../E.27/tests/forward-after-green.log) show `ORA-20210: whitespace regression` before the fix and `TRIM_PASS` afterward.

### Clean up the forward workflow

Preserve any results you need and close any outside terminal using the clone. In CLI mode, run `cd "$E27_TRAINING"`. Use your file manager to delete only the 2.x disposable clone. Its folder is `foundation-2x` in CLI mode and `APEX_CICD_E.27_Foundation_2x` in VS Code mode. Keep the parent training directory for the reverse exercise.

## 3. Receive the related changes in 1.x

For **2.x → 1.x**, start with a fresh 1.x receiver at `training/e27/trim` (recorded commit `1c12d620f2263e3962493669cd31bd6c1ff5e966`). That published commit already contains the 1.x whitespace fix and is the recorded parent of the three receiving changes.

### Clone the 1.x receiver

Use the terminal where you set `E27_TRAINING`. Clone 1.x, then set the local main of this fresh training copy to the recorded baseline. Set the training identity before creating the receiving commits.

```bash
git clone https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git "$E27_TRAINING/foundation-1x"
cd "$E27_TRAINING/foundation-1x"
git fetch --no-tags origin tag training/e27/trim
git switch --detach training/e27/trim
git switch -C main
git config user.name 'Foundation training'
git config user.email 'foundation-training@example.invalid'
git status --short --branch
```

**Checkpoint:** Local `main` is clean at `1c12d62`.

### Fetch 2.x and select the dependent commits

Pick these source commits in order:

1. `fee54cf54c91240186d4ca5923de02922ad5246c` adds `sql/greeting_limit.sql`, which returns 80.
2. `83c6bfbaa1bebf6943be953df62397d5910aa17c` makes `sql/format_message.sql` call the limit.
3. `a2df0c83fd6cee92fa245895c0a7aedb0d9175f6` updates `sql/install.sql` to compile the limit before the formatter.

Skip `874ab1719dfc288a5440eedb8edf1b6d6786f972`, which adds the separate 2.x diagnostics file. The [complete reverse SQL](#complete-sql-added-by-the-reverse-transfer) shows how the selected files fit together.

Fetch 2.x main and inspect the changed files in all four source commits.

```bash
git remote add partner https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git
git fetch --no-tags partner main
git fetch --no-tags partner tag training/e27/limit tag training/e27/diagnostics tag training/e27/formatter tag training/e27/install
git show --format=oneline --name-only \
  training/e27/limit \
  training/e27/diagnostics \
  training/e27/formatter \
  training/e27/install
git diff HEAD partner/main -- sql
```

### Apply and verify the three changes

Cherry-pick the three training tags in order and inspect the resulting commits, changed files and source trailers. The source-to-receiver diff for the three transferred files should be empty.

```bash
git cherry-pick -x training/e27/limit training/e27/formatter training/e27/install
git rev-list --count training/e27/trim..HEAD
git diff --name-only training/e27/trim HEAD -- sql
git log --reverse --format=%B training/e27/trim..HEAD
git diff --exit-code training/e27/install HEAD -- sql/greeting_limit.sql sql/format_message.sql sql/install.sql
test ! -e sql/diagnostics.sql && printf 'PASS: diagnostics.sql was left behind\n'
```

**Checkpoint:** Local `main` is three commits ahead of `1c12d62`. The changed files are `sql/greeting_limit.sql`, `sql/format_message.sql` and `sql/install.sql`. The 1.x API still declares `legacy_write`. Diagnostics stays on 2.x. The [transfer map](../E.27/tests/transfer-map.json) and [receiving diff](../E.27/tests/reverse-received.diff) preserve the original result.

### Clean up the reverse workflow

Preserve any results you need and close any outside terminal using the clone. In CLI mode, run `cd "$E27_TRAINING"`. Use your file manager to delete only the 1.x disposable clone. Its folder is `foundation-1x` in CLI mode and `APEX_CICD_E.27_Foundation_1x` in VS Code mode.

## 4. Recognize success and recover safely

### Completion and recovery

You have completed the Git lesson when you can identify the sender and receiver in each exercise, show why one commit went forward and three came back, and show that diagnostics stayed on 2.x. These local history checks do not execute Oracle. The published exercise additionally passed real receiving SQL checks and independent release validation.

If cherry-pick reports a conflict, stop rather than guessing which SQL to keep. In the affected local clone, `git cherry-pick --abort` returns to the pre-transfer state. A maintainer can deliberately resolve a conflict with `git cherry-pick --continue`, then rerun the receiving checks. Do not push these historical training copies over the newer published main. For future real work, start from current receiving main, fetch again if it advances, compare and select afresh, validate, then publish normally. E.28 adds the receiving PR review step.

Continue with E.28 to review these same SQL selections in the receiving repositories before merging.

[Next lesson · E.28 receiving pull requests (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/?mode=cli)

## Reference: receiving SQL and real validation

This section is for repeating the Oracle checks with the prepared lab operator. You can finish the local Git lesson above without a database. Full SQL qualification requires the existing APEX_CICD checkout containing this guide's verifier, authenticated GitHub CLI and the prepared apex-cicd/apex-db Podman service. GitHub Actions also validated the releases in its own disposable Oracle service. No APEX page or migration runs in E.27.

Open a terminal at the root of the existing APEX_CICD checkout. In VS Code, you can open the project folder and choose **Terminal → New Terminal**. The validation command below checks for `tests/foundation_partners.py` and `progress/E.27/new_tests.manifest` before it starts.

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

Both line contracts expect history row 1 to contain `Hello World`. Follow the input to see what each proves. Here 1.x receives the complete literal `Hello World` in `legacy_write`. In the 2.x contract below, the caller supplies the template `greeting` and the single name `World`; `template_write` calls the formatter to produce the stored message. Neither clean-input example exercises the whitespace defect.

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

The transferred formatter also receives these assertions. In the first SQL literal, there is one space on each side of World. The expected result has one separator and no trailing space. The second assertion constructs 81 characters with `rpad`. It passes only when the formatter raises `-20106`. An accepted long name triggers the test failure `-20211`. The first assertion runs on releases with the trim fix and the second on releases with the length limit.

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

**Checkpoint:** Each installed fixture prints COMMON_PASS, LINE_1_PASS or LINE_2_PASS, and E27_COMPLETE. The final runner summary is **Tests: 1; failed: 0**. That is one registered integration entry checking four releases. The original fixture rows show ID 0 = retained greeting, ID 1 = Hello World and language = en. The [actual live query](../E.27/tests/live-review.log) records those values. An invalid prerequisite, error or missing pass marker is a stop condition.

## Published source identities

[APEX_CICD_E.27_Foundation_1x v1.1.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.0) uses source `f9ee14a6fb2988832142378f15c9da94e137d0cf` and archive SHA-256 `8f8d50011c0db89eff2be9b607640828c82b34f9e849a3d586efa7009a9b6a58`.

[APEX_CICD_E.27_Foundation_1x v1.1.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.1) uses source `303ab08f0ffe2b8447e635673191507d7befa430` and archive SHA-256 `6287130ae10e42667245e32c3696e916d8c654a8bc82320c5f2b8da7515aa5c8`.

[APEX_CICD_E.27_Foundation_2x v2.0.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.0) uses source `c590048f59519821a6e6a8ab02b3b39677b60840` and archive SHA-256 `741710475f87985cf8ab940753814d5ef871f055de33390e4d1db00b0e5591c8`.

[APEX_CICD_E.27_Foundation_2x v2.0.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.1) uses source `3b14831cb1b8df1e32a1b2c6e134af9f5244d2e5` and archive SHA-256 `63d3a623153a3a2e8439665ce0df7587f7981b674e106acfb839b65e4cc81e67`.

The [release inventory](../E.27/tests/releases.json) is machine-readable. A3 downloads all four published archives, verifies checksums/source IDs, compares every archived file byte with its tagged Git source, then runs the actual SQLPlus installer/contracts against fresh Oracle schemas. Hosted jobs separately validate their exact revision before native GitHub release publication. The archived [1.x history](../E.27/tests/foundation-1x.bundle) and [2.x history](../E.27/tests/foundation-2x.bundle) preserve the Git exercise without storing credentials.

For baseline independence, peer snapshots before/after each baseline publication match exactly. The retained baseline schemas also remain unchanged. When 2.0.0 was published, 1.x had an unreleased maintenance commit ahead of its still-selected 1.1.0 release; that main SHA remained fixed throughout the publication. Independence here proves no peer update/release was required, not that every main branch is frozen forever at its initial commit.

## Native workflow and scope limits

Use the repository's manual Validate and release SQL simulation workflow to select a version. Its release job depends on the Oracle validation job and publishes the selected checked SHA, not whichever main happens to point to later. Existing baseline workflows and release URLs remain directly inspectable on GitHub. For a future maintenance release, record both repository state and intended source revision first, validate the revision, and use a new version/tag. No release overwrite or force push is part of this procedure.

The expected negative checks expose the original whitespace defect and missing prerequisite. The missing-prerequisite run correctly stopped with an O/S error; the initial matcher was corrected to recognize that output. An initial isolated regression launcher path failed preflight and was rerun with the absolute launcher path. Final ordered gates are separate from these development observations. No failed assertion was waived. The guide establishes bounded SQL-fixture transfer behavior; APEX migration, operational availability and production delivery remain outside E.27. E.28 introduces receiving PRs, E.29 runs the APEX demonstration, and E.30 introduces the full branch workflow.
