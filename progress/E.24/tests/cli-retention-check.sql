set serveroutput on
begin
 if user<>'E24_TARGET' or sys_context('USERENV','CON_NAME')<>'E24CLIPDB' then raise_application_error(-20004,'Wrong isolated retention target');end if;
 dbms_output.put_line('PASS owned isolated E24_TARGET/E24CLIPDB');
end;
/
set serveroutput on
set pagesize 100 linesize 200
whenever sqlerror exit failure rollback
declare n number; a number; bad number; begin
 select count(*),sum(case when country_code='PL' and greeting_text='Retained greeting '||to_number(substr(request_key,-2)) and actor='E24_USER' then 0 else 1 end) into n,bad from greeting_requests where request_key like 'E24-RETAIN-%';
 select count(*) into a from greeting_audit where request_key like 'E24-RETAIN-%' and country_code='PL' and actor='E24_USER';
 if n<>20 or a<>20 or nvl(bad,0)<>0 then raise_application_error(-20001,'Retained request/audit fields changed');end if;
 select count(*) into n from apex_applications where application_id=812103 and alias='E24-QUALIFY' and owner='E24_TARGET' and workspace='E24_TARGET_APP';
 if n<>1 then raise_application_error(-20002,'Native installed application identity differs from explicit mapping');end if;
 select count(*) into n from user_objects where status='INVALID' and object_name in ('GREETING_CONTRACT','HELLO_ENTRY_API','SECURE_GREETINGS');
 if n<>0 then raise_application_error(-20003,'Invalid native production definitions');end if;
 dbms_output.put_line('PASS exact target identity, valid definitions and all fields of twenty retained request/audit pairs');
end;
/
