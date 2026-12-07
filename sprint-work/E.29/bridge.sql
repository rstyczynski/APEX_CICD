-- E.29 domain bridge over the actual Hello/World persisted greeting API.
create table e29_consumers(component varchar2(20) primary key, version varchar2(20) not null, maintenance number(1) default 0 not null check(maintenance in(0,1)));
insert into e29_consumers values('Hello','1.1.0',0);
insert into e29_consumers values('World','1.1.0',0);
create table e29_requests(request_id varchar2(80) primary key,component varchar2(20) not null,contract varchar2(20) not null,greeting_id number not null references greeting_history(greeting_id),greeting_text varchar2(261) not null);
create table e29_migrations(component varchar2(20) primary key,version varchar2(20) not null);
create or replace package e29_bridge authid definer as
 procedure legacy_write(p_component varchar2,p_request varchar2);
 procedure template_write(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list);
 function read_message(p_request varchar2) return varchar2;
end;
/
create or replace package body e29_bridge as
 procedure save_message(c varchar2,r varchar2,contract_name varchar2) is
  m number; v varchar2(261); n number; gid number;
 begin
  savepoint e29_request;
  select maintenance into m from e29_consumers where component=c;
  if m<>0 then raise_application_error(-20201,'component maintenance'); end if;
  select count(*) into n from e29_requests where request_id=r;
  if n<>0 then raise_application_error(-20202,'duplicate request'); end if;
  -- The actual application API serializes this history insert with its existing
  -- readiness lock. The new row is identified within that same transaction.
  v:=lab_runtime.record_greeting;
  select max(greeting_id) into gid from greeting_history;
  insert into e29_requests values(r,c,contract_name,gid,v);
 exception when others then rollback to e29_request; raise;
 end;
 procedure legacy_write(p_component varchar2,p_request varchar2) is begin
  save_message(p_component,p_request,'legacy');
 end;
 procedure template_write(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list) is begin
  if p_template<>'configured-greeting' or p_parameters.count<>1 or p_parameters(1)<>p_component then raise_application_error(-20203,'unsupported template/parameters'); end if;
  save_message(p_component,p_request,'template');
 end;
 function read_message(p_request varchar2) return varchar2 is v varchar2(261); begin
  select h.greeting_text into v from e29_requests r join greeting_history h on h.greeting_id=r.greeting_id where r.request_id=p_request;
  return v;
 end;
end;
/
create or replace procedure hello_consumer(p_request varchar2) as begin e29_bridge.legacy_write('Hello',p_request); end;
/
create or replace procedure world_consumer(p_request varchar2) as begin e29_bridge.legacy_write('World',p_request); end;
/
commit;
