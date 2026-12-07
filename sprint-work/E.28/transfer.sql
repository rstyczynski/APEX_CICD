begin
if format_message(' World ')<>'Hello World' then raise_application_error(-20210,'whitespace regression'); end if;
end;
/
declare n number; begin
select count(*) into n from all_objects where owner=sys_context('USERENV','CURRENT_SCHEMA') and object_name='GREETING_LIMIT' and object_type='FUNCTION';
if n=1 then
execute immediate q'[begin
if format_message(rpad('x',80,'x'))<>'Hello '||rpad('x',80,'x') then raise_application_error(-20212,'boundary rejected'); end if;
begin
if format_message(rpad('x',81,'x')) is not null then raise_application_error(-20211,'long name accepted'); end if;
exception when others then if sqlcode<>-20106 then raise; end if; end;
end;]';
end if;
dbms_output.put_line('TRANSFER_PASS');
end;
/
