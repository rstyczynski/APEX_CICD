set serveroutput on
select component,version from lab_components order by component;
select application_id,application_name,owner from apex_applications where application_id in(829001,829002);
select greeting_id,greeting_text from greeting_history order by greeting_id;
select object_name,object_type,status from user_objects where status<>'VALID';
declare n number; begin
 select count(*) into n from user_errors where name<>'DATABASECHANGELOG_DETAILS';
 if n<>0 then raise_application_error(-20211,'compiled errors'); end if;
 select count(*) into n from greeting_history where greeting_text='Hello World';
 if n<>1 then raise_application_error(-20212,'retained baseline missing'); end if;
 hello_consumer('baseline-hello');world_consumer('baseline-world');commit;
 if e29_bridge.read_message('baseline-hello')<>'Hello World' or e29_bridge.read_message('baseline-world')<>'Hello World' then raise_application_error(-20213,'consumer readback'); end if;
 dbms_output.put_line('E29_BASELINE_NATIVE_APP_AND_CONSUMERS_PASS');
end;
/
