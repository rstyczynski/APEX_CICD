whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
create user E27_FORWARD_FIXED_6654000 no authentication quota 20m on users;
alter session set current_schema=E27_FORWARD_FIXED_6654000;
create table history(id number primary key, message varchar2(100));
create table details(id number primary key references history(id), template varchar2(20), person varchar2(80));
create table settings(k varchar2(20) primary key,v varchar2(20));
insert into settings values('language','en');
insert into history values(0,'retained greeting');
insert into details values(0,'literal','retained greeting');
commit;

create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||trim(p_name);
end;
/

create or replace procedure save_message(i number,msg varchar2,t varchar2,p varchar2,fail_between boolean default false) is
begin
savepoint paired_call;
insert into history values(i,msg);
if fail_between then raise_application_error(-20101,'injected between writes'); end if;
insert into details values(i,t,p);
exception when others then rollback to paired_call; raise;
end;
/

create or replace package foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list);
end;
/
create or replace package body foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list) is begin
if t is null or t<>'greeting' or names.count<>1 or names(1) is null then raise_application_error(-20103,'template and one name required'); end if;
save_message(i,format_message(names(1)),t,names(1));
end;
end;
/

declare n number; begin
select count(*) into n from all_objects where owner=sys_context('USERENV','CURRENT_SCHEMA') and status<>'VALID';
if n<>0 then raise_application_error(-20201,'invalid objects'); end if;
if format_message('World')<>'Hello World' then raise_application_error(-20202,'render mismatch'); end if;
begin save_message(99,'test','literal','test',true); raise_application_error(-20203,'missing injected failure');
exception when others then if sqlcode<>-20101 then raise; end if; end;
commit;
select count(*) into n from history where id=99;
if n<>0 then raise_application_error(-20204,'partial row leaked'); end if;
select count(*) into n from details where id=99;
if n<>0 then raise_application_error(-20204,'partial detail leaked'); end if;
select count(*) into n from history where id=0 and message='retained greeting';
if n<>1 then raise_application_error(-20205,'baseline lost'); end if;
select count(*) into n from settings where k='language' and v='en';
if n<>1 then raise_application_error(-20206,'configuration lost'); end if;
dbms_output.put_line('COMMON_PASS'); end;
/

begin foundation.template_write(1,'greeting',sys.odcivarchar2list('World')); commit; end;
/
declare s varchar2(100); n number; begin
select message into s from history where id=1;
if s<>'Hello World' then raise_application_error(-20207,'line contract failed'); end if;
select count(*) into n from details where id=1;
if n<>1 then raise_application_error(-20208,'detail missing'); end if;
dbms_output.put_line('LINE_2_PASS'); end;
/
begin
begin foundation.template_write(2,'invalid',sys.odcivarchar2list('World')); raise_application_error(-20209,'invalid template accepted');
exception when others then if sqlcode<>-20103 then raise; end if; end;
end;
/

