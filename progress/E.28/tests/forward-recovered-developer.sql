create user E28_1796681908038847000 no authentication quota 20m on users;
alter session set current_schema=E28_1796681908038847000;
@/tmp/e28_1796681908038847000/sql/install.sql
@/tmp/e28_1796681908038847000/tests/common.sql
@/tmp/e28_1796681908038847000/tests/contract.sql
@/tmp/e28_1796681908038847000/tests/transfer.sql
prompt E28_COMPLETE
