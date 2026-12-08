-- Prepared assertion: run only after the actual before-state capture and page deployment.
set serveroutput on
select application_id,owner,alias from apex_applications where application_id=829004;
select page_id,page_title from apex_application_pages where application_id=829004 and page_id=1;
select label from apex_application_page_buttons where application_id=829004 and page_id=1 and button_name='CREATE_GREETING';
declare n number;begin
 select count(*) into n from apex_applications where application_id=829004 and owner='E29_VISUAL';
 if n<>1 then raise_application_error(-20390,'visual after owner mismatch');end if;
 select count(*) into n from apex_application_page_buttons where application_id=829004 and page_id=1 and button_name='CREATE_GREETING' and label='Save partner greeting';
 if n<>1 then raise_application_error(-20391,'visual after control mismatch');end if;
 select count(*) into n from apex_application_pages where application_id=829004 and page_id=1 and page_title='Hello/World - partner update';
 if n<>1 then raise_application_error(-20397,'visual after title mismatch');end if;
 dbms_output.put_line('E29_VISUAL_AFTER_PAGE_NATIVE_METADATA_PASS');
end;
/
