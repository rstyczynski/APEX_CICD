set serveroutput on
DECLARE n number; a number; denied number; BEGIN
select count(*) into n from greeting_requests where request_key='E24-ROUNDTRIP-UI-01' and country_code='PL' and greeting_text='Hello APEXlang reconstructed UI' and actor='E24_USER';
select count(*) into a from greeting_audit where request_key='E24-ROUNDTRIP-UI-01' and country_code='PL' and actor='E24_USER';
select (select count(*) from greeting_requests where request_key='E24-ROUNDTRIP-UI-DENIED')+(select count(*) from greeting_audit where request_key='E24-ROUNDTRIP-UI-DENIED') into denied from dual;
if n<>1 or a<>1 or denied<>0 then raise_application_error(-20001,'browser exact pair / denied-row assertion failed');end if;
dbms_output.put_line('PASS exact browser success pair, duplicate remains one pair, country denial has zero rows');
END;
/
select count(*) deleted_page_count from apex_application_pages where application_id=812103 and page_id=10;
select count(*) deleted_asset_count from apex_application_static_files where application_id=812103 and file_name='fidelity-probe.bin';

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
