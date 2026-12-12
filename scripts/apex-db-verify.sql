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
