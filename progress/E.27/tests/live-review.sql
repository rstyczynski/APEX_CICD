whenever sqlerror exit failure rollback
alter session set container=FREEPDB1;
set pagesize 100
set linesize 160
set serveroutput on

prompt RELEASE_v1.1.1
alter session set current_schema=E27_RELEASED_V1_1_1_347828000;
select id,message from history order by id;
select k,v from settings;
select format_message(' World ') as trimmed_greeting from dual;

prompt RELEASE_v2.0.1
alter session set current_schema=E27_RELEASED_V2_0_1_201105000;
select id,message from history order by id;
select k,v from settings;
select format_message(' World ') as trimmed_greeting from dual;

exit
