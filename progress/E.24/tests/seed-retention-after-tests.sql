set serveroutput on
begin
 for i in 1..20 loop
  insert into greeting_requests values('PL','E24-RETAIN-'||to_char(i,'FM00'),'Retained greeting '||i,'E24_USER');
  insert into greeting_audit values('PL','E24-RETAIN-'||to_char(i,'FM00'),'E24_USER');
 end loop;
 commit;
end;
/
@qualification/target-check.sql
