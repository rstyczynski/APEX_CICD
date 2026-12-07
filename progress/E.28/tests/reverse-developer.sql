create user E28_1796682161954620000 no authentication quota 20m on users;
alter session set current_schema=E28_1796682161954620000;
@/tmp/e28_1796682161954620000/sql/install.sql
@/tmp/e28_1796682161954620000/tests/common.sql
@/tmp/e28_1796682161954620000/tests/contract.sql
@/tmp/e28_1796682161954620000/tests/transfer.sql
prompt E28_COMPLETE
