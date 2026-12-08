set serveroutput on
declare
  existing_objects number;
  existing_apps number;
begin
  if sys_context('USERENV', 'SESSION_USER') <> 'E29_QUALIFIED' then
    raise_application_error(-20410, 'Expected the isolated E29_QUALIFIED migration user');
  end if;
  select count(*) into existing_objects from user_objects
   where object_name in ('GREETING_HISTORY', 'E29_REQUESTS', 'LAB_COMPONENTS');
  select count(*) into existing_apps from apex_applications where application_id = 829003;
  if existing_objects > 0 or existing_apps > 0 then
    raise_application_error(-20411, 'Migration target is already installed. Use chapter 9 for retained apps.');
  end if;
  dbms_output.put_line('E29_EMPTY_MIGRATION_TARGET');
end;
/
