create table e29_greeting_details(
 greeting_id number primary key,
 template_name varchar2(30) not null,
 parameters_json clob not null check(parameters_json is json),
 greeting_text varchar2(261) not null,
 constraint e29_details_history_fk foreign key(greeting_id) references greeting_history(greeting_id)
);
create or replace trigger e29_details_capture after insert on greeting_history for each row
begin
 insert into e29_greeting_details(greeting_id,template_name,parameters_json,greeting_text)
 values(:new.greeting_id,'literal',json_object('message' value :new.greeting_text returning clob),:new.greeting_text);
end;
/
create or replace package e29_foundation_v2 authid definer as
 procedure write_greeting(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list);
end;
/
create or replace package body e29_foundation_v2 as
 procedure write_greeting(p_component varchar2,p_request varchar2,p_template varchar2,p_parameters sys.odcivarchar2list) is
  m number; n number; hi number; wi number; gid number; v varchar2(261); fv varchar2(30);
 begin
  savepoint e29_v2_request;
  select version into fv from lab_components where component='Foundation';
  if fv<>'2.0.0' then raise_application_error(-20270,'Foundation 2 not activated'); end if;
  select maintenance into m from e29_consumers where component=p_component;
  if m<>0 then raise_application_error(-20201,'component maintenance'); end if;
  select count(*) into n from e29_requests where request_id=p_request;
  if n<>0 then raise_application_error(-20202,'duplicate request'); end if;
  if p_template<>'configured-greeting' then raise_application_error(-20271,'unknown template'); end if;
  n:=p_parameters.count;
  if n=1 and p_parameters(1)=p_component then
   -- The existing component release selects its named configured defaults.
   -- Store the resolved structured entry parameters, never an arbitrary message.
   select default_entry_id into hi from hello_config where config_id=1;
   select default_entry_id into wi from world_config where config_id=1;
  elsif n=2 then
   hi:=to_number(p_parameters(1));wi:=to_number(p_parameters(2));
  else raise_application_error(-20272,'structured entry parameters required');
  end if;
  v:=lab_runtime.record_greeting(hi,wi);
  select max(greeting_id) into gid from greeting_history;
  insert into e29_requests values(p_request,p_component,'template',gid,v);
  update e29_greeting_details set template_name=p_template,
   parameters_json=json_array(hi,wi returning clob),greeting_text=v where greeting_id=gid;
 exception when others then rollback to e29_v2_request; raise;
 end;
end;
/
