set serveroutput on
select application_id,owner from apex_applications where application_id=829003;
select label from apex_application_page_buttons where application_id=829003 and page_id=1 and button_name='CREATE_GREETING';
declare n number; begin
 select count(*) into n from apex_application_page_buttons where application_id=829003 and page_id=1 and button_name='CREATE_GREETING' and label='Create greeting';
 if n<>1 then raise_application_error(-20278,'qualified before page mismatch'); end if;
 dbms_output.put_line('QUALIFIED_BEFORE_NATIVE_METADATA_PASS');
end;
/
