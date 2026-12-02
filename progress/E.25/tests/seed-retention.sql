begin
 for i in 1..20 loop
  insert into greeting_requests values('PL','E25-RETAIN-'||to_char(i,'FM00'),'E25 retained greeting '||i,'E24_USER');
  insert into greeting_audit values('PL','E25-RETAIN-'||to_char(i,'FM00'),'E24_USER');
 end loop;
 commit;
end;
/
select count(*) as retained_requests from greeting_requests where request_key like 'E25-RETAIN-%';
select count(*) as retained_audits from greeting_audit where request_key like 'E25-RETAIN-%';
