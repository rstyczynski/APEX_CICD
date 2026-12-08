set serveroutput on
begin
 begin
  e29_bridge.template_write('Hello','must-not-exist','configured-greeting',sys.odcivarchar2list('Hello'));
  raise_application_error(-20277,'new API unexpectedly available at old Foundation');
 exception when others then
  if sqlcode<>-6550 or instr(upper(sqlerrm),'E29_FOUNDATION_V2')=0 then raise; end if;
  dbms_output.put_line('TEMPLATE_IMPLEMENTATION_ABSENT_AT_FOUNDATION_1_1');
 end;
end;
/
insert into hello_entries(entry_text) values('Hola');
insert into world_entries(entry_text) values('Mundo');
commit;
