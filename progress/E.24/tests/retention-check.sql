set serveroutput on
set pagesize 100 linesize 200
declare n number; a number; bad number; begin
 select count(*),sum(case when country_code='PL' and greeting_text='Retained greeting '||to_number(substr(request_key,-2)) and actor='E24_USER' then 0 else 1 end) into n,bad from greeting_requests where request_key like 'E24-RETAIN-%';
 select count(*) into a from greeting_audit where request_key like 'E24-RETAIN-%' and country_code='PL' and actor='E24_USER';
 if n<>20 or a<>20 or nvl(bad,0)<>0 then raise_application_error(-20001,'Retained request/audit fields changed');end if;
 dbms_output.put_line('PASS all fields of twenty retained request/audit pairs');
end;
/
select application_id,workspace,owner,alias from apex_applications where application_id=812103;
select count(*) invalid_production_objects from user_objects where status='INVALID' and object_name in ('GREETING_CONTRACT','HELLO_ENTRY_API','SECURE_GREETINGS');
