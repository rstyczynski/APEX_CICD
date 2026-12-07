insert into lab_components values('Foundation',1,'1.1.0');
insert into lab_components values('Hello',1,'1.1.0');
insert into lab_components values('World',1,'1.1.0');
insert into lab_state values('Application',null,'ready','E29 isolated complete baseline');
insert into lab_state values('Foundation','Application','ready','Foundation 1.1.0');
insert into lab_state values('Hello','Application','ready','Hello 1.1.0');
insert into lab_state values('World','Application','ready','World 1.1.0');
insert into hello_entries(entry_text) values('Hello');
insert into world_entries(entry_text) values('World');
insert into hello_config(config_id,default_entry_id) select 1,min(entry_id) from hello_entries;
insert into world_config(config_id,default_entry_id) select 1,min(entry_id) from world_entries;
insert into e29_consumers values('Hello','1.1.0',0);
insert into e29_consumers values('World','1.1.0',0);
declare v varchar2(261); begin v:=lab_runtime.record_greeting; if v<>'Hello World' then raise_application_error(-20210,'baseline greeting'); end if; end;
/
commit;
