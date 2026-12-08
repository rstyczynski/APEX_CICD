set serveroutput on
select application_id,page_id,button_name,label from apex_application_page_buttons where application_id=829002 and page_id=1;
select page_id,page_title from apex_application_pages where application_id=829002 and page_id=1;
declare n number; begin
 select count(*) into n from apex_application_page_buttons where application_id=829002 and page_id=1 and button_name='CREATE_GREETING' and label='Save partner greeting';
 if n<>1 then raise_application_error(-20216,'updated target control missing'); end if;
 select count(*) into n from (select * from e29_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20217,'page deployment changed original history'); end if;
 dbms_output.put_line('E29_INSTALLED_AFTER_STATE_PASS_NO_BROWSER_CLAIM');
end;
/
