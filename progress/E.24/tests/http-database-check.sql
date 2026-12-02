set serveroutput on
DECLARE n number; a number; denied number; BEGIN
select count(*) into n from greeting_requests where request_key='E24-ROUNDTRIP-HTTP-01' and country_code='PL' and greeting_text='Hello APEXlang round trip' and actor='E24_USER';
select count(*) into a from greeting_audit where request_key='E24-ROUNDTRIP-HTTP-01' and country_code='PL' and actor='E24_USER';
select (select count(*) from greeting_requests where request_key='E24-ROUNDTRIP-HTTP-DENIED')+(select count(*) from greeting_audit where request_key='E24-ROUNDTRIP-HTTP-DENIED') into denied from dual;
if n<>1 or a<>1 or denied<>0 then raise_application_error(-20001,'HTTP exact pair / denied-row assertion failed');end if;
dbms_output.put_line('PASS exact HTTP success pair, duplicate remains one pair, country denial has zero rows');
END;
/
select count(*) deleted_page_count from apex_application_pages where application_id=812103 and page_id=10;
select count(*) deleted_asset_count from apex_application_static_files where application_id=812103 and file_name='fidelity-probe.bin';
