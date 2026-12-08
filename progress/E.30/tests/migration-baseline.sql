set serveroutput on
select component,version from lab_components order by component;
select application_id,owner from apex_applications where application_id=830002;
begin
 hello_consumer('baseline-hello');world_consumer('baseline-world');
 e29_bridge.legacy_write('World','legacy-text-proof','Legacy E29 arbitrary text');commit;
 if e29_bridge.read_message('legacy-text-proof')<>'Legacy E29 arbitrary text' then raise_application_error(-20275,'legacy arbitrary-text behavior'); end if;
 dbms_output.put_line('QUALIFIED_LEGACY_1_1_ARBITRARY_TEXT_PASS');
end;
/
declare n number; begin
 select count(*) into n from user_objects where object_name='E29_GREETING_DETAILS';
 if n<>0 then raise_application_error(-20276,'new schema already present at 1.1 baseline'); end if;
 dbms_output.put_line('FOUNDATION_2_SCHEMA_ABSENT_AT_BASELINE');
end;
/
