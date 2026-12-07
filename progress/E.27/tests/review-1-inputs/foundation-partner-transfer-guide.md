# Foundation partner transfer guide

Status: Review draft — implementation is demonstrated; managed handover acceptance is pending.

## Purpose and boundaries

Maintain Foundation 1.x and 2.x independently while transferring only selected compatible SQL changes between their main branches. [E.27 design](../progress/E.27/sprint_E.27_design.md) owns the accepted exercise; [PLAN](../PLAN.md#sprint-e27---produce-the-foundation-partner-transfer-guide) assigns PBI-127 and PBI-128. The [implementation record](../progress/E.27/sprint_E.27_implementation.md) distinguishes observed results from pending work. E.28 adds the running APEX page/migration; E.29 adds feature/develop/release branches and linked PRs. This guide's fixture releases are plain SQL simulations, not native SQLcl PROJECT releases or production upgrades.

## Repositories and responsibilities

The private [1.x repository](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x) maintains baseline 1.1.0; the private [2.x repository](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x) maintains baseline 2.0.0. Each has main, its own Oracle validation workflow and manual release job. The progress/guide repository remains APEX_CICD. A partner is a named Git remote, never a submodule.

A maintainer fetches, compares and selects commits. The receiving maintainer validates the receiving contract before publishing main. Git owns history; GitHub Actions exposes validation and release sequencing. SQLPlus executes these small fixture scripts. If future work uses a native SQLcl PROJECT, its matching pinned release/build and native lifecycle are mandatory; this simulation does not replace them.

## Prerequisites and baseline SQL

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

## Obtain and inspect the baselines

Clone each repository independently into an operator-selected working directory. Check out the recorded baseline tag when reproducing the baseline; switch back to main for transfers. Record exact tag/main SHAs rather than assuming a moving branch still matches a release. These native Git commands create no partner submodule.

```bash
git clone https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git foundation-1x
git clone https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git foundation-2x
git -C foundation-1x show v1.1.0:LINE
git -C foundation-2x show v2.0.0:LINE
```

Expected line identities are 1 and 2. The release assets must match their SOURCE_SHA and SHA256SUMS before SQL is executed. Do not mix SQL from one revision with a test receipt from another.

## Independent validation and publication

The workflow first checks source whitespace, then runs the actual installer/common/line assertions against a fresh Oracle service. The separate release job depends on successful validation and runs only for workflow_dispatch. It archives the exact checked SQL/tests, writes its source SHA/checksum, and publishes a tagged simulation release through native GitHub release tooling. It does not publish on an ordinary push. Select a baseline tag to reproduce that release source; select a newly validated main revision for a maintenance release. Never overwrite an existing release to hide a failure.

Before and after each publication, record the peer main SHA and its release list. Independence means the peer need not be updated or released in lockstep. Its selected baseline tag/release must remain unchanged; distinguish a later unreleased main commit from its released baseline. The E.27 peer snapshots and tagged source identities provide this evidence.

## Forward transfer: exactly one SQL fix

The initial common formatter leaves whitespace in a name. On the 2.x baseline the assertion that format_message(' World ') equals 'Hello World' fails with ORA-20210. The selected 1.x fix changes only the formatter return expression to trim(p_name). It is one source commit; the receiving delta must contain exactly one commit.

The complete corrected SQL is:

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||trim(p_name);
end;
/
```

From the receiving 2.x clone, confirm a clean main; add partner only if absent, verify its URL, fetch main, compare the affected SQL at both recorded revisions and inspect the selected source commit. Then cherry-pick its explicit SHA with attribution. Actual IDs/results are recorded below after qualification. Run the receiving Oracle assertions, including the formerly failing whitespace case, before pushing.

## Reverse transfer: dependent SQL without unrelated work

The source 2.x line adds greeting_limit, enforces that limit in format_message, and updates install.sql to install the prerequisite first. Transfer these three selected commits in source/dependency order. A separate sql/diagnostics.sql change remains on 2.x and must not appear on 1.x. A missing-prerequisite run must fail; a clean textual application alone cannot establish compatibility.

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

Inspect the receiving diff and commit mapping, verify the excluded diagnostics file is absent, then run the 1.x contract and long-name refusal assertions. If remote main advances, fetch and revalidate the updated receiving revision before publishing. For a conflict use native git cherry-pick --abort to restore the pre-transfer state, or resolve deliberately and continue with git cherry-pick --continue followed by fresh checks. Never force-push main as recovery.

## Qualification results and handover

Exact results and reproducible commands follow. No Product Owner handover acceptance or sprint closure is claimed. [Test record](../progress/E.27/sprint_E.27_tests.md) owns the gate outcomes. The managed live handover will follow both receiving clones, show SQL diffs/query results and trace commits to checked releases.


## Exact observed transfers

Forward: 1.x source 1c12d62 becomes 2.x receiving commit 3b14831, exactly one commit after c590048. Its diff changes only the formatter return expression. [Comparison](../progress/E.27/tests/forward-comparison.diff), [received diff](../progress/E.27/tests/forward-received.diff), [expected failing assertion](../progress/E.27/tests/forward-before-red.log) and [corrected assertion](../progress/E.27/tests/forward-after-green.log) preserve the actual observations.

Reverse: source fee54cf (limit function), 83c6bfb (dependent formatter) and a2df0c8 (installer ordering) become fbab563, 4bd2f89 and 303ab08 on 1.x, in that order. The selected sequence contains three dependent SQL commits, satisfying the required minimum of two. Source 874ab17 adds diagnostics and is excluded. The [source comparison](../progress/E.27/tests/reverse-comparison.diff), [received diff](../progress/E.27/tests/reverse-received.diff) and [full commit mapping](../progress/E.27/tests/transfer-map.json) show exact scope and attribution. Fresh rehearsal cherry-picks naturally have different receiving commit IDs; their selected SQL is the same.

## Rehearse the recorded transfers in fresh clones

The commands below reproduce the historical starting points in fresh temporary clones, then work on local main. They leave the current published main branches intact. For a future transfer, begin from the receiver's current clean main and repeat comparison/selection against the actual sender, then validate before a normal fast-forward push. The fixed source IDs below are the recorded exercise, not a policy to apply them repeatedly.

Git first checks out the selected release tag, then creates the local main at the recorded receiving baseline. It fetches the partner main so the selected source commits are available, compares their affected SQL and applies only explicit SHAs. No feature or develop branch is created.

```bash
cd "$(git rev-parse --show-toplevel)"
E27_REPLAY_ROOT=$(mktemp -d /tmp/e27-guide-replay.XXXXXX)
git clone --quiet --branch v2.0.0 https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git "$E27_REPLAY_ROOT/foundation-2x"
git -C "$E27_REPLAY_ROOT/foundation-2x" switch -c main
git -C "$E27_REPLAY_ROOT/foundation-2x" remote add partner https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git
git -C "$E27_REPLAY_ROOT/foundation-2x" fetch partner main
git -C "$E27_REPLAY_ROOT/foundation-2x" diff HEAD 1c12d62 -- sql/format_message.sql
git -C "$E27_REPLAY_ROOT/foundation-2x" cherry-pick -x 1c12d62
git -C "$E27_REPLAY_ROOT/foundation-2x" rev-list --count v2.0.0..HEAD

git clone --quiet --branch v1.1.0 https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git "$E27_REPLAY_ROOT/foundation-1x"
git -C "$E27_REPLAY_ROOT/foundation-1x" switch -c main 1c12d62
git -C "$E27_REPLAY_ROOT/foundation-1x" remote add partner https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git
git -C "$E27_REPLAY_ROOT/foundation-1x" fetch partner main
git -C "$E27_REPLAY_ROOT/foundation-1x" diff HEAD partner/main -- sql
git -C "$E27_REPLAY_ROOT/foundation-1x" cherry-pick -x fee54cf 83c6bfb a2df0c8
git -C "$E27_REPLAY_ROOT/foundation-1x" rev-list --count 1c12d62..HEAD
test ! -f "$E27_REPLAY_ROOT/foundation-1x/sql/diagnostics.sql"
```

Expected counts are 1 forward and 3 reverse. The final test returns zero because diagnostics.sql is absent. Inspect git log --format=full in either clone for the -x source attribution. The forward diff has one changed SQL expression; the reverse diff has the prerequisite, its use and installer update, without diagnostics.

### Explain the Oracle verification before running it

The baseline SQL and reverse SQL above are the complete installer inputs. The small verify_fixture.py helper copies those files to a unique /tmp directory inside the prepared lab container, creates a fresh no-authentication E27-owned schema, then invokes SQLPlus on the actual install.sql and test scripts. SQLPlus resolves @@ includes itself. The helper does not implement a release/deployment pipeline or parse SQL into a substitute engine. SQL errors, operating-system errors, invalid objects or missing completion markers fail the check. It retains each small fixture schema and its SQL/log for inspection instead of deleting evidence after a failure.

Its preparation and calls are the following SQL, with a unique generated schema substituted for E27_CI and the copied container paths substituted for the relative script paths. Use this standalone CI form only in a fresh disposable Oracle service because E27_CI may already exist in a retained service.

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

The helper also verifies the transferred SQL with these complete assertion blocks. The first applies when the trim fix is present; the second applies when the length prerequisite is present.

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

In the same shell as the rehearsal commands, run the two receiving fixtures. This requires Python 3 and the prepared apex-cicd/apex-db service described above; it performs no APEX work.

```bash
python3 sprint-work/E.27/verify_fixture.py "$E27_REPLAY_ROOT/foundation-2x" guide-forward
python3 sprint-work/E.27/verify_fixture.py "$E27_REPLAY_ROOT/foundation-1x" guide-reverse
```

Expected visible results are COMMON_PASS, LINE_2_PASS or LINE_1_PASS, and E27_COMPLETE, with no error. The helper writes the unique schema and source paths to matching JSON records under progress/E.27/tests. Retained fixture data must show ID 0 = retained greeting, ID 1 = Hello World and language = en. The [fresh live inspection](../progress/E.27/tests/live-review.log) shows those exact values from both released receiving fixtures.

## Published source identities

[APEX_CICD_E.27_Foundation_1x v1.1.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.0) uses source `f9ee14a6fb2988832142378f15c9da94e137d0cf` and archive SHA-256 `8f8d50011c0db89eff2be9b607640828c82b34f9e849a3d586efa7009a9b6a58`.

[APEX_CICD_E.27_Foundation_1x v1.1.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.1) uses source `303ab08f0ffe2b8447e635673191507d7befa430` and archive SHA-256 `6287130ae10e42667245e32c3696e916d8c654a8bc82320c5f2b8da7515aa5c8`.

[APEX_CICD_E.27_Foundation_2x v2.0.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.0) uses source `c590048f59519821a6e6a8ab02b3b39677b60840` and archive SHA-256 `741710475f87985cf8ab940753814d5ef871f055de33390e4d1db00b0e5591c8`.

[APEX_CICD_E.27_Foundation_2x v2.0.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.1) uses source `3b14831cb1b8df1e32a1b2c6e134af9f5244d2e5` and archive SHA-256 `63d3a623153a3a2e8439665ce0df7587f7981b674e106acfb839b65e4cc81e67`.

The [release inventory](../progress/E.27/tests/releases.json) is machine-readable. A3 downloads all four published archives, verifies checksums/source IDs, compares every archived file byte with its tagged Git source, then runs the actual SQLPlus installer/contracts against fresh Oracle schemas. Hosted jobs separately validate their exact revision before native GitHub release publication. The archived [1.x history](../progress/E.27/tests/foundation-1x.bundle) and [2.x history](../progress/E.27/tests/foundation-2x.bundle) preserve the Git exercise without storing credentials.

For baseline independence, peer snapshots before/after each baseline publication match exactly. The retained baseline schemas also remain unchanged. When 2.0.0 was published, 1.x had an unreleased maintenance commit ahead of its still-selected 1.1.0 release; that main SHA remained fixed throughout the publication. Independence here proves no peer update/release was required, not that every main branch is frozen forever at its initial commit.

## Native workflow and scope limits

Use the repository's manual Validate and release SQL simulation workflow to select a version. Its release job depends on the Oracle validation job and publishes the selected checked SHA, not whichever main happens to point to later. Existing baseline workflows and release URLs remain directly inspectable on GitHub. For a future maintenance release, record both repository state and intended source revision first, validate the revision, and use a new version/tag. No release overwrite or force push is part of this procedure.

The expected negative checks expose the original whitespace defect and missing prerequisite. The missing-prerequisite run correctly stopped with an O/S error; the initial matcher was corrected to recognize that output. An initial isolated regression launcher path failed preflight and was rerun with the absolute launcher path. Final ordered gates are separate from these development observations. No failed assertion was waived. The guide establishes bounded SQL-fixture transfer behavior; APEX migration, operational availability and production delivery remain outside E.27.
