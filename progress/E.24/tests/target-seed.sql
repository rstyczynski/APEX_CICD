set serveroutput on
insert into country_permissions values ('E24_USER','PL','Y');
insert into hello_entries(entry_text,active) values ('unrelated sentinel','Y');
begin
 for i in 1..20 loop
  insert into greeting_requests values('PL','E24-RETAIN-'||to_char(i,'FM00'),'Retained greeting '||i,'E24_USER');
  insert into greeting_audit values('PL','E24-RETAIN-'||to_char(i,'FM00'),'E24_USER');
 end loop;
 commit;
end;
/
select count(*) requests_seeded from greeting_requests;
