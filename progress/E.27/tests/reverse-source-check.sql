whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
create user E27_REVERSE_SOURCE_CHECK_888757000 no authentication quota 20m on users;
alter session set current_schema=E27_REVERSE_SOURCE_CHECK_888757000;
set serveroutput on
@/tmp/e27_reverse_source_check_888757000/sql/install.sql
@/tmp/e27_reverse_source_check_888757000/tests/common.sql
@/tmp/e27_reverse_source_check_888757000/tests/contract.sql
begin if format_message(' World ')<>'Hello World' then raise_application_error(-20210,'whitespace regression'); end if; end;
/
begin begin if format_message(rpad('x',81,'x')) is not null then raise_application_error(-20211,'long name accepted'); end if; exception when others then if sqlcode<>-20106 then raise; end if; end; end;
/
