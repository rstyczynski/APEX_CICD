## Cleanup: remove this tutorial's training targets

Run cleanup after completing the final checks and before ending the tutorial.
This removes the training application's data as well as its schema. Save any
nonsecret results you want to keep first. Close the application and database
sessions for the target. Shared workspaces, LAB_USER, authoring schemas and
other tutorials are preserved.

From the progress checkout root, the helper selects an allowlisted app/schema
pair, checks that the app and workspace belong to that pair, removes the APEX
application through APEX_INSTANCE_ADMIN, unregisters the workspace schema,
and drops the database user CASCADE. SQLPlus errors fail cleanup. It checks
that both the app and schema are absent, prints TUTORIAL_TARGET_REMOVED and
can be repeated when they are already absent. It uses only the prepared
container's local SYSDBA interface; it does not read or print passwords.
The complete SQL below receives its two parameters from the helper's fixed
profile mapping, not arbitrary user input.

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
       or (target_schema='E30_MIGRATION' and target_app=830002)) then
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

### Run target cleanup

Close the app and preserve nonsecret receipts before cleanup. Run this in the
same Terminal B as the completed fresh route. The selected role file must
match the exact path generated for that route. The other route and any retained
credentials remain available.

```bash
(
  set -eu
  test "$(cat "$E30_RUN/progress-root")" = "$E30_ROOT"
  cd "$E30_ROOT"
  case "${E29_TRANSIENT_INPUT:-}" in
    "$E30_RUN/patch.json") profile=e30-patch ;;
    "$E30_RUN/migration.json") profile=e30-migration ;;
    *) printf '%s\n' 'Select the role file from this fresh E.30 route' >&2; exit 1 ;;
  esac
  if test -f "$E29_TRANSIENT_INPUT"; then
    python3 docs/training/scripts/cleanup_target.py "$profile"
    rm -f -- "$E29_TRANSIENT_INPUT"
  fi
)
unset E29_TRANSIENT_INPUT
```

Require **TUTORIAL_TARGET_REMOVED** for the selected route. If continuing with
the other route, keep this shell and the verified downloads.

### Remove the disposable local clones and downloads

After both role files are absent, optionally remove the scratch tree created
by this run. The ownership marker must identify this exact run. The progress
checkout and the separate replay logs remain available.

```bash
(
  set -eu
  test "$(cat "$E30_RUN/progress-root")" = "$E30_ROOT"
  cd "$E30_ROOT"
  test "$(cat .local-apex/e30/.e30-replay-owner)" = "$E30_RUN"
  test ! -f "$E30_RUN/patch.json"
  test ! -f "$E30_RUN/migration.json"
  printf 'Remove this run’s E.30 scratch clones and downloads? [y/N] '
  read -r answer
  if [ "$answer" = y ]; then rm -rf -- .local-apex/e30; fi
)
```
