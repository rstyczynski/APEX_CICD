set serveroutput on
set pagesize 100 linesize 200
select country_code,request_key,greeting_text,actor from greeting_requests order by request_key;
select country_code,request_key,actor from greeting_audit order by request_key;
declare n number; a number; begin
 select count(*) into n from greeting_requests where request_key='E24-BASELINE-UI' and greeting_text='Hello APEXlang baseline' and actor='E24_USER' and country_code='PL';
 select count(*) into a from greeting_audit where request_key='E24-BASELINE-UI' and actor='E24_USER' and country_code='PL';
 if n<>1 or a<>1 then raise_application_error(-20001,'Baseline success/duplicate did not preserve exactly one matching request/audit pair');end if;
 dbms_output.put_line('PASS exact greeting and single request/audit pair after browser duplicate refusal');
end;
/
