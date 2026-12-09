# Advanced exercise: Upgrade Foundation in separate maintenance windows

Draft operating sequence for [PBI-134](../../../BACKLOG.md#pbi-134-teach-the-staged-foundation-upgrade-as-an-advanced-exercise). The [exercise design](design.md) defines the learning goals, prerequisites and acceptance checks. This sequence comes from the original E.29 Chapters 5–8. The separated draft still needs its own learner replay.

Complete [E.29 Chapter 4](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/#confirm-the-home-page-update) in an isolated training lab. Keep the exercise checkout, the saved `e29_target` connection, and the original Bash session with `E29_WORK`, `E29_PROGRESS` and `E29_SQL_HOME`. Start with app 829003 showing **Save partner greeting** and all three contracts at 1.1.0. Use the same CLI or VS Code workflow as in E.29. The fenced mode markers identify mode-specific material carried over for the final walkthrough.

## 1. Preserve the baseline and upgrade the real Foundation

The [E.14 journey](../../../progress/E.29/../E.14/sprint_E.14_increment_demo.md) supplied the separate-window/recovery scenario. E.29 uses the actual app schema and independently produced native releases. The bridge's legacy and template paths call the actual lab_runtime persistence API, retain configuration and identify successful consumer requests. Per-consumer maintenance rejects the migrating consumer while the other can write and read back committed greetings. The finite workload below is an experiment, not an unlimited availability guarantee or production fencing qualification.

### Establish the actual 1.1 contract boundary

Start with the database state left by E.29 Chapter 4 after the Home page update. The 1.1.4 baseline established the starting contract. Foundation, Hello and World use contract 1.1.0. The baseline uses the legacy API to save greetings from free-form text.

The runtime package preserves the APEX-facing text function and exposes the inserted history ID to the legacy and typed writers.


```sql
-- E.29 runtime package. Keep the text-only function for the APEX page
-- and callers that do not need the generated history key.
create or replace package lab_runtime authid definer as
    procedure assert_ready;

    function record_greeting (
        p_hello_id number default null,
        p_world_id number default null
    ) return varchar2;

    procedure record_greeting_with_id (
        p_greeting out varchar2,
        p_greeting_id out number,
        p_hello_id number default null,
        p_world_id number default null
    );

end;
/

create or replace package body lab_runtime as

    procedure assert_ready is
        v_state varchar2(20);
        n       number;
    begin
    -- Serializes admitted mutations with the transition into maintenance.
        select
            state
        into v_state
        from
            lab_state
        where
            state_key = 'Application'
        for update nowait;

        if v_state <> 'ready'
        or v_state is null then
            raise_application_error(-20300, 'Application is unavailable: assembly or maintenance');
        end if;

        select
            count(*)
        into n
        from
            lab_state
        where
            state_key in ( 'Foundation', 'Hello', 'World' )
            and state = 'ready';

        if n <> 3 then
            raise_application_error(-20301, 'A required component is unavailable');
        end if;
        select
            count(*)
        into n
        from
            lab_components
        where
                installed = 1
            and component in ( 'Foundation', 'Hello', 'World' )
            and version in ( '1.1.0', '2.0.0' );

        if n <> 3 then
            raise_application_error(-20302, 'Unsupported installed component versions');
        end if;
    end;

    procedure record_greeting_with_id (
        p_greeting out varchar2,
        p_greeting_id out number,
        p_hello_id number default null,
        p_world_id number default null
    ) is

        h_id     number;
        w_id     number;
        h_text   varchar2(100 char);
        w_text   varchar2(100 char);
        h_prefix varchar2(30 char);
        w_prefix varchar2(30 char);
        who      varchar2(255 char) := coalesce(apex_application.g_user,
                                           sys_context('USERENV', 'SESSION_USER'));
    begin
        assert_ready;
        if who is null
           or upper(who) in ( 'NOBODY', 'APEX_PUBLIC_USER', 'ANONYMOUS' ) then
            raise_application_error(-20303, 'An authenticated user is required');
        end if;

        execute immediate 'select e.entry_id,e.entry_text,c.prefix from hello_entries e cross join hello_config c where c.config_id=1 and e.entry_id=coalesce(:id,c.default_entry_id) and e.active=''Y'''
        into
            h_id,
            h_text,
            h_prefix
            using p_hello_id;
        execute immediate 'select e.entry_id,e.entry_text,c.prefix from world_entries e cross join world_config c where c.config_id=1 and e.entry_id=coalesce(:id,c.default_entry_id) and e.active=''Y'''
        into
            w_id,
            w_text,
            w_prefix
            using p_world_id;
        p_greeting := h_prefix
                    || trim(h_text)
                    || ' '
                    || w_prefix
                    || trim(w_text);

        insert into greeting_history (
            hello_entry_id,
            world_entry_id,
            hello_text,
            world_text,
            hello_prefix,
            world_prefix,
            greeting_text,
            actor
        ) values ( h_id,
                   w_id,
                   trim(h_text),
                   trim(w_text),
                   h_prefix,
                   w_prefix,
                   p_greeting,
                   who )
        returning greeting_id into p_greeting_id;
    exception
        when no_data_found then
            raise_application_error(-20304, 'Select active Hello and World entries or configure active defaults');
    end;

    function record_greeting (
        p_hello_id number default null,
        p_world_id number default null
    ) return varchar2 is
        greeting varchar2(261 char);
        greeting_id number;
    begin
        record_greeting_with_id(greeting, greeting_id, p_hello_id, p_world_id);
        return greeting;
    end;

end;
/
```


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
   lab_runtime.record_greeting_with_id(v,gid);
  else
   lab_runtime.assert_ready;
   if length(explicit_message)>261 or trim(explicit_message) is null then raise_application_error(-20204,'invalid legacy text'); end if;
   select e.entry_id,e.entry_text,c.prefix into hi,ht,hp from hello_entries e join hello_config c on c.default_entry_id=e.entry_id where c.config_id=1 and e.active='Y';
   select e.entry_id,e.entry_text,c.prefix into wi,wt,wp from world_entries e join world_config c on c.default_entry_id=e.entry_id where c.config_id=1 and e.active='Y';
   v:=explicit_message;
   insert into greeting_history(hello_entry_id,world_entry_id,hello_text,world_text,hello_prefix,world_prefix,greeting_text,actor)
    values(hi,wi,ht,wt,hp,wp,v,actor_name)
    returning greeting_id into gid;
  end if;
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
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/legacy-boundary.log" 2>&1 <<SQL || { cat "$E29_WORK/legacy-boundary.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-baseline-observe.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/legacy-boundary.log"
) && (
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/new-contract-absence.log" 2>&1 <<SQL || { cat "$E29_WORK/new-contract-absence.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-api-absence.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/new-contract-absence.log"
)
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
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/preserved-baseline.log" 2>&1 <<SQL || { cat "$E29_WORK/preserved-baseline.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/preserve-before-migration.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/preserved-baseline.log"
)
```

The actual capture retained four original rows and both default configurations: [execution record](../../../progress/E.29/tests/qualified-preserve-before.log). Source and target application IDs, installed contracts and native ZIP identities must agree with the selected experiment before continuing.

### Explain the native Foundation 2 expansion

Install the [2.0.2 Foundation package](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-foundation) to add the Foundation 2 schema and template API. Both consumers continue to use contract 1.1.0 until their own cutovers.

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
  lab_runtime.record_greeting_with_id(v,gid,hi,wi);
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

### Deliver the schema/API transition through PROJECT

::: {.cli}

```bash
git -C "$E29_WORK/APEX_CICD_E.29_Foundation_2x" switch --detach training-bug69-foundation
```

:::

::: {.vscode}

To inspect the original Foundation release shown here, click the branch or tag in the partner status bar and choose **v2.0.1**. The Bash replay below downloads `training-bug69-foundation`.

![The foundation release tag in its own repository.](../../../progress/E.29/screenshots/steps/foundation-tag.png){style="--preview-width: 55.74%"}

Use Quick Open (⌘P or Ctrl+P) and select **package_bodies/e29_foundation_v2.sql**.

![Open the tagged foundation source.](../../../progress/E.29/screenshots/steps/foundation-picker.png){style="--preview-width: 55.74%"}

![The foundation SQL from the selected release.](../../../progress/E.29/screenshots/steps/foundation-source.png)

:::

Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29_Foundation_2x" &&
out="$repo/artifact/foundation" &&
mkdir -p "$out" &&
git -C "$repo" fetch origin tag training-bug69-foundation &&
gh release download training-bug69-foundation --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$out" &&
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-foundation^{commit}')" &&
(cd "$out" && shasum -a 256 -c SHA256SUMS) &&
python3 "$E29_PROGRESS/sprint-work/E.29/verify_artifact.py" "$repo" training-bug69-foundation "$out/e29-foundation-bug69-2.0.2.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -u
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/foundation-legacy-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/foundation-legacy-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-foundation-traffic.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/foundation-legacy-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/foundation-deploy.log" 2>&1 <<SQL || { cat "$E29_WORK/foundation-deploy.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/foundation/e29-foundation-bug69-2.0.2.zip
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/foundation-deploy.log" &&
      grep -Fq 'Liquibase: Update has been successful' "$E29_WORK/foundation-deploy.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/foundation-observe.log" 2>&1 <<SQL || { cat "$E29_WORK/foundation-observe.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-foundation-observe.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/foundation-observe.log"
  ) || exit 1
)
```

**Checkpoint:** [actual qualification](../../../progress/E.29/tests/qualified-foundation-observe.log) shows Foundation 2.0.0, both consumers still 1.1.0, 84 matching greeting/representation rows and all 80 legacy requests. The native update summary describes only the selected artifact's changelog inventory. It is not a complete count of the compound target's already applied inputs. No direct SQL substitutes for PROJECT deployment, and no new technology or custom deployment control plane is used.

## 2. Migrate Hello while World remains active

Install the [2.0.1 Hello package](https://github.com/rstyczynski/APEX_CICD_E.29/releases/tag/training-bug69-hello) during the Hello maintenance window. It moves Hello to the template API while World continues using its legacy contract.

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

### Execute the Hello sequence visibly

Download the native 1.x `training-bug69-hello` release into its own folder so its SOURCE_SHA/SHA256SUMS do not overwrite the page release's records. Inspect both before continuing. Chapter 4 shows how to pass the mapping and ZIP to `PROJECT DEPLOY`. Use a fresh baseline target, not the already completed target.

::: {.cli}

```bash
git -C "$E29_WORK/APEX_CICD_E.29" switch --detach training-bug69-hello
```

:::

::: {.vscode}

Choose **File: Open Folder** from the Command Palette to return to the receiver checkout.

![Open a different local checkout.](../../../progress/E.29/screenshots/steps/folder-command.png){style="--preview-width: 55.74%"}

Select **APEX_CICD_E.29** under the exercise folder.

![Select the receiver checkout.](../../../progress/E.29/screenshots/steps/hello-folder.png){style="--preview-width: 55.74%"}

To inspect the original Hello release shown here, click the branch or tag in the receiver status bar and choose **v2.0.0**. The Bash replay below downloads `training-bug69-hello`.

![The hello release tag in its own repository.](../../../progress/E.29/screenshots/steps/hello-tag.png){style="--preview-width: 55.74%"}

Use Quick Open (⌘P or Ctrl+P) and select **procedures/hello_consumer.sql**.

![Open the tagged hello source.](../../../progress/E.29/screenshots/steps/hello-picker.png){style="--preview-width: 55.74%"}

![The hello SQL from the selected release.](../../../progress/E.29/screenshots/steps/hello-source.png)

:::

Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29" &&
out="$repo/artifact/hello" &&
mkdir -p "$out" &&
git -C "$repo" fetch origin tag training-bug69-hello &&
gh release download training-bug69-hello --repo rstyczynski/APEX_CICD_E.29 --dir "$out" &&
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-hello^{commit}')" &&
(cd "$out" && shasum -a 256 -c SHA256SUMS) &&
python3 "$E29_PROGRESS/sprint-work/E.29/verify_artifact.py" "$repo" training-bug69-hello "$out/e29-hello-bug69-2.0.1.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -u
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-start.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-start.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/hello-window-start.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-start.log"
  ) || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/world-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/traffic-during-hello.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  # Verify the interruption marker before recovery.
  if (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-interruption.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-interruption.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/hello-interrupt.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-interruption.log"
  ); then
    printf 'Unexpected successful interruption command\n'
    exit 1
  else
    grep -Fx E29_EXPECTED_HELLO_INTERRUPTION "$E29_WORK/hello-interruption.log" || exit 1
  fi
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-recovery.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-recovery.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/hello-recovery.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-recovery.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-native-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/world-native-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/traffic-native-hello.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-native-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  (
    cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-deploy.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-deploy.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/hello/e29-hello-bug69-2.0.1.zip
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-deploy.log" &&
      grep -Fq 'Liquibase: Update has been successful' "$E29_WORK/hello-deploy.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
)
```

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
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/mixed-version.log" 2>&1 <<SQL || { cat "$E29_WORK/mixed-version.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/mixed-version.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/mixed-version.log"
)
```

[Functional test record](../../../progress/E.29/sprint_E.29_tests.md) owns the actual results and overlap evidence. Update the gallery with real readable captures when window access returns.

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
(
  cd "$E29_WORK/APEX_CICD_E.29" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/structured-parameters.log" 2>&1 <<SQL || { cat "$E29_WORK/structured-parameters.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-typed-params.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/structured-parameters.log"
)
```

## 3. Migrate World while Hello remains active

Install the partner’s [2.0.3 World package](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x/releases/tag/training-bug69-world) during the World maintenance window. World moves to the template API while Hello stays active. The native changesets build on the installed baseline and preserve existing data.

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

### Execute the second native window

Select/download the independently produced World input, then run its displayed SQL in the same order. Keep the traffic in its own connection. Verify the repository, archive name and SOURCE_SHA before invoking PROJECT.

::: {.cli}

```bash
git -C "$E29_WORK/APEX_CICD_E.29_Foundation_2x" switch --detach training-bug69-world
```

:::

::: {.vscode}

Choose **File: Open Folder** from the Command Palette to return to the partner checkout.

![Open a different local checkout.](../../../progress/E.29/screenshots/steps/folder-command.png){style="--preview-width: 55.74%"}

Select **APEX_CICD_E.29_Foundation_2x** under the exercise folder.

![Select the partner checkout.](../../../progress/E.29/screenshots/steps/world-folder.png){style="--preview-width: 55.74%"}

To inspect the original World release shown here, click the branch or tag in the partner status bar and choose **v2.0.0**. The Bash replay below downloads `training-bug69-world`.

![The world release tag in its own repository.](../../../progress/E.29/screenshots/steps/world-tag.png){style="--preview-width: 55.74%"}

Use Quick Open (⌘P or Ctrl+P) and select **procedures/world_consumer.sql**.

![Open the tagged world source.](../../../progress/E.29/screenshots/steps/world-picker.png){style="--preview-width: 55.74%"}

![The world SQL from the selected release.](../../../progress/E.29/screenshots/steps/world-source.png)

:::

Git fetches the named training tag explicitly so even a checkout that predates the corrected edition can verify it. The byte comparator inventories the ZIP and compares each native distribution file with the selected Git tag. A different inventory, digest, source commit or file content fails this step. Start with an empty artifact directory.

```bash
repo="$E29_WORK/APEX_CICD_E.29_Foundation_2x" &&
out="$repo/artifact/world" &&
mkdir -p "$out" &&
git -C "$repo" fetch origin tag training-bug69-world &&
gh release download training-bug69-world --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$out" &&
test "$(cat "$out/SOURCE_SHA")" = "$(git -C "$repo" rev-parse 'training-bug69-world^{commit}')" &&
(cd "$out" && shasum -a 256 -c SHA256SUMS) &&
python3 "$E29_PROGRESS/sprint-work/E.29/verify_artifact.py" "$repo" training-bug69-world "$out/e29-world-bug69-2.0.3.zip" "$out/verified.json"
```

**Fresh migration target only.** Run the database steps below only during the corresponding migration window.

```bash
(
  set -u
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-start.log" 2>&1 <<SQL || { cat "$E29_WORK/world-start.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/world-window-start.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-start.log"
  ) || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/traffic-during-world.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  if (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-interruption.log" 2>&1 <<SQL || { cat "$E29_WORK/world-interruption.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/world-interrupt.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-interruption.log"
  ); then
    printf 'Unexpected successful interruption command\n'
    exit 1
  else
    grep -Fx E29_EXPECTED_WORLD_INTERRUPTION "$E29_WORK/world-interruption.log" || exit 1
  fi
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-recovery.log" 2>&1 <<SQL || { cat "$E29_WORK/world-recovery.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/world-recovery.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-recovery.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/hello-native-traffic.log" 2>&1 <<SQL || { cat "$E29_WORK/hello-native-traffic.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/traffic-native-world.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/hello-native-traffic.log"
  ) &
  E29_TRAFFIC_PID=$!
  (
    cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
    sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
      > "$E29_WORK/world-deploy.log" 2>&1 <<SQL || { cat "$E29_WORK/world-deploy.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set define on
define DEFAULTS_FILE = '"$E29_MAPPING"'
project deploy -file artifact/world/e29-world-bug69-2.0.3.zip
prompt E29_NATIVE_COMPLETE
exit success
SQL
    e29_check_log "$E29_WORK/world-deploy.log" &&
      grep -Fq 'Liquibase: Update has been successful' "$E29_WORK/world-deploy.log"
  ) || exit 1
  wait "$E29_TRAFFIC_PID" || exit 1
)
```

**Checkpoint:** both consumers must end at 2.0.0 with maintenance off. The final state is the union of the two independently installed native inputs, not evidence that one old repository tree describes every subsequently installed component.

## 4. Verify preservation, exact requests and handoff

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
(
  cd "$E29_WORK/APEX_CICD_E.29_Foundation_2x" && e29_check_project || exit 1
  sql -nohistory -noupdates -home "$E29_SQL_HOME" -S -L -name e29_target \
    > "$E29_WORK/final-preservation.log" 2>&1 <<SQL || { cat "$E29_WORK/final-preservation.log"; exit 1; }
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
@"$E29_PROGRESS/progress/E.29/tests/qualified-final-preservation.sql"
prompt E29_NATIVE_COMPLETE
exit success
SQL
  e29_check_log "$E29_WORK/final-preservation.log"
)
```

Require E29_EXACTLY_ONCE_PRESERVED_HISTORY_CONFIGURATION_PASS. Stop and diagnose any missing marker or mismatch before claiming the migration succeeded.

The [test record](../../../progress/E.29/sprint_E.29_tests.md), [requirement checklist](../../../progress/E.29/sprint_E.29_requirements_evidence.md), [handover](../../../progress/E.29/sprint_E.29_handover.md) and [archive](../../../progress/E.29/chat/index.html) retain actual observations and gaps. Native/SQL evidence is supported by the later actual [authenticated browser execution](../../../progress/E.29/tests/browser-acceptance.md) and [graphical source replay](../../../progress/E.29/tests/vscode-graphical-replay.md). The gallery retains actual interactions, dated failures and recovery without substituting screenshots for functional checks.
