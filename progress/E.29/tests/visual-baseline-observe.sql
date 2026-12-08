set serveroutput on
select page_id,page_title from apex_application_pages where application_id=829004 and page_id=1;
select application_id,owner,alias,version from apex_applications where application_id=829004;
select label from apex_application_page_buttons where application_id=829004 and page_id=1 and button_name='CREATE_GREETING';
select component,version from lab_components order by component;
select component,version,maintenance from e29_consumers order by component;
select count(*) baseline_history_rows from greeting_history;
declare n number; begin
 select count(*) into n from apex_applications where application_id=829004 and owner='E29_VISUAL' and alias='E29-VISUAL';
 if n<>1 then raise_application_error(-20380,'visual app mapping mismatch');end if;
 select count(*) into n from apex_application_page_buttons where application_id=829004 and page_id=1 and button_name='CREATE_GREETING' and label='Create greeting';
 if n<>1 then raise_application_error(-20381,'visual baseline control mismatch');end if;
 select count(*) into n from lab_components where component in('Foundation','Hello','World') and installed=1 and version='1.1.0';
 if n<>3 then raise_application_error(-20382,'visual baseline contracts mismatch');end if;
 select count(*) into n from e29_consumers where version='1.1.0' and maintenance=0;
 if n<>2 then raise_application_error(-20383,'visual consumer baseline mismatch');end if;
 select count(*) into n from greeting_history;
 if n<>1 then raise_application_error(-20384,'visual baseline history count');end if;
 select count(*) into n from greeting_history where greeting_text='Hello World';
 if n<>1 then raise_application_error(-20385,'visual baseline text mismatch');end if;
 select count(*) into n from user_objects where object_name in('E29_GREETING_DETAILS','E29_FOUNDATION_V2');
 if n<>0 then raise_application_error(-20386,'visual baseline already expanded');end if;
 dbms_output.put_line('E29_VISUAL_BASELINE_READY_FOR_REAL_UI_CAPTURE');
 dbms_output.put_line('NO_BROWSER_CAPTURE_OR_SUBMISSION_ASSERTED');
end;
/
