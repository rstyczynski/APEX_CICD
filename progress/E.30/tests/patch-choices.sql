set serveroutput on
insert into hello_entries(entry_text) values('Hello E30');
insert into world_entries(entry_text) values('World release');
commit;
select entry_id,entry_text from hello_entries order by entry_id;
select entry_id,entry_text from world_entries order by entry_id;
select format_message(' World ') native_trim_result from dual;
