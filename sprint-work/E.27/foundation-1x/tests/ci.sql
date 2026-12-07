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
