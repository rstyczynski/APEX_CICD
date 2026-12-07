whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
create user E27_RELEASED_V2_0_1_588148000 no authentication quota 20m on users;
alter session set current_schema=E27_RELEASED_V2_0_1_588148000;
set serveroutput on
@/tmp/e27_released_v2_0_1_588148000/sql/install.sql
@/tmp/e27_released_v2_0_1_588148000/tests/common.sql
@/tmp/e27_released_v2_0_1_588148000/tests/contract.sql
begin if format_message(' World ')<>'Hello World' then raise_application_error(-20210,'whitespace regression'); end if; end;
/
