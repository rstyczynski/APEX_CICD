set serveroutput on
select count(*) history_rows from greeting_history;
select count(*) successful_request_ids from e29_requests;
select count(*) representation_rows from e29_greeting_details;
declare n number; begin
 select count(*) into n from greeting_history;
 if n<>369 then raise_application_error(-20280,'repeat changed history');end if;
 select count(*) into n from e29_requests;
 if n<>368 then raise_application_error(-20281,'repeat changed requests');end if;
 select count(*) into n from e29_greeting_details;
 if n<>369 then raise_application_error(-20282,'representation mismatch');end if;
 select count(*) into n from (select * from e29_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20283,'original history lost');end if;
 select count(*) into n from e29_consumers where version='2.0.0' and maintenance=0;
 if n<>2 then raise_application_error(-20284,'consumer state');end if;
 dbms_output.put_line('E29_NATIVE_REPEAT_PRESERVATION_PASS');
end;
/

declare n number; begin
 select count(*) into n from apex_applications where application_id=829003 and owner='E29_QUALIFIED';
 if n<>1 then raise_application_error(-20387,'qualified app mapping lost');end if;
 select count(*) into n from apex_application_page_buttons where application_id=829003 and page_id=1 and button_name='CREATE_GREETING' and label='Save partner greeting';
 if n<>1 then raise_application_error(-20388,'qualified page changed');end if;
 dbms_output.put_line('E29_QUALIFIED_APP_AND_DATA_UNCHANGED_AFTER_VISUAL_PREPARATION');
end;
/
