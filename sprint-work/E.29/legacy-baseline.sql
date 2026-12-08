create or replace package e29_bridge authid definer as
 procedure legacy_write(p_component varchar2,p_request varchar2);
 procedure legacy_write(p_component varchar2,p_request varchar2,p_message varchar2);
 procedure template_write(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list);
 function read_message(p_request varchar2) return varchar2;
end;
/
create or replace package body e29_bridge as
 procedure save_message(c varchar2,r varchar2,explicit_message varchar2 default null) is
  m number; v varchar2(261); n number; gid number;
  hi number; wi number; ht varchar2(100); wt varchar2(100); hp varchar2(30); wp varchar2(30);
  actor_name varchar2(255):=coalesce(apex_application.g_user,sys_context('USERENV','SESSION_USER'));
 begin
  savepoint e29_request;
  select maintenance into m from e29_consumers where component=c;
  if m<>0 then raise_application_error(-20201,'component maintenance'); end if;
  select count(*) into n from e29_requests where request_id=r;
  if n<>0 then raise_application_error(-20202,'duplicate request'); end if;
  if explicit_message is null then
   v:=lab_runtime.record_greeting;
  else
   lab_runtime.assert_ready;
   if length(explicit_message)>261 or trim(explicit_message) is null then raise_application_error(-20204,'invalid legacy text'); end if;
   select e.entry_id,e.entry_text,c.prefix into hi,ht,hp from hello_entries e join hello_config c on c.default_entry_id=e.entry_id where c.config_id=1 and e.active='Y';
   select e.entry_id,e.entry_text,c.prefix into wi,wt,wp from world_entries e join world_config c on c.default_entry_id=e.entry_id where c.config_id=1 and e.active='Y';
   v:=explicit_message;
   insert into greeting_history(hello_entry_id,world_entry_id,hello_text,world_text,hello_prefix,world_prefix,greeting_text,actor)
    values(hi,wi,ht,wt,hp,wp,v,actor_name);
  end if;
  select max(greeting_id) into gid from greeting_history;
  insert into e29_requests values(r,c,'legacy',gid,v);
 exception when others then rollback to e29_request; raise;
 end;
 procedure legacy_write(p_component varchar2,p_request varchar2) is begin save_message(p_component,p_request); end;
 procedure legacy_write(p_component varchar2,p_request varchar2,p_message varchar2) is begin
  if p_message is null then raise_application_error(-20204,'legacy text required'); end if;
  save_message(p_component,p_request,p_message);
 end;
 procedure template_write(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list) is begin
  -- Native deferred binding: the Foundation 2 package arrives only in its
  -- separately staged schema/API expansion. Legacy 1.1 calls do not use it.
  execute immediate 'begin e29_foundation_v2.write_greeting(:c,:r,:t,:p); end;'
   using p_component,p_request,p_template,p_parameters;
 end;
 function read_message(p_request varchar2) return varchar2 is v varchar2(261); begin
  select h.greeting_text into v from e29_requests r join greeting_history h on h.greeting_id=r.greeting_id where r.request_id=p_request;
  return v;
 end;
end;
/
