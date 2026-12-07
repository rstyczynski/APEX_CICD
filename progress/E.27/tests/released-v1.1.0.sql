whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
create user E27_RELEASED_V1_1_0_615137000 no authentication quota 20m on users;
alter session set current_schema=E27_RELEASED_V1_1_0_615137000;
set serveroutput on
@/tmp/e27_released_v1_1_0_615137000/sql/install.sql
@/tmp/e27_released_v1_1_0_615137000/tests/common.sql
@/tmp/e27_released_v1_1_0_615137000/tests/contract.sql
