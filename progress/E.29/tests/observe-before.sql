set serveroutput on
select application_id,owner,alias from apex_applications where application_id between 829001 and 829002;
select application_id,page_id,button_name,label from apex_application_page_buttons where application_id=829002 and page_id=1;
select greeting_id,greeting_text from greeting_history order by greeting_id;
declare n number; begin
 select count(*) into n from apex_applications where application_id=829002 and owner='E29_TARGET2';
 if n<>1 then raise_application_error(-20214,'target app mapping missing'); end if;
 select count(*) into n from apex_application_page_buttons where application_id=829002 and page_id=1 and button_name='CREATE_GREETING' and label='Create greeting';
 if n<>1 then raise_application_error(-20215,'before control missing'); end if;
 dbms_output.put_line('E29_INSTALLED_BEFORE_STATE_PASS_NO_BROWSER_CLAIM');
end;
/
