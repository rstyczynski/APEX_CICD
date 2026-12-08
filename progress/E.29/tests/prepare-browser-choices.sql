set serveroutput on
insert into hello_entries(entry_text) values('Hello E29');
insert into world_entries(entry_text) values('World review');
commit;
select entry_id,entry_text from hello_entries where entry_text='Hello E29';
select entry_id,entry_text from world_entries where entry_text='World review';
select count(*) existing_matching_greetings from greeting_history where greeting_text='Hello E29 World review';
