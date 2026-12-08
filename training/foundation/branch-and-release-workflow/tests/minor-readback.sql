set serveroutput on
begin
 if greeting_limit<>80 then raise_application_error(-20420,'native limit mismatch');end if;
 if format_message(rpad('x',80,'x'))<>'Hello '||rpad('x',80,'x') then raise_application_error(-20421,'80 boundary failed');end if;
 begin
  if format_message(rpad('x',81,'x')) is not null then raise_application_error(-20422,'81 accepted');end if;
 exception when others then if sqlcode<>-20106 then raise;end if;end;
 dbms_output.put_line('E30_NATIVE_MINOR_80_ACCEPTED_81_REJECTED_PASS');
end;
/
set serveroutput on
select greeting_id,greeting_text from greeting_history order by greeting_id;
declare n number;begin
 if format_message(' World ')<>'Hello World' then raise_application_error(-20410,'native trim failed');end if;
 select count(*) into n from greeting_history where greeting_text='Hello E30 World release';
 if n<>1 then raise_application_error(-20411,'browser exact readback');end if;
 select count(*) into n from greeting_history;
 if n<>2 then raise_application_error(-20412,'unexpected history count');end if;
 select count(*) into n from (select * from e30_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20413,'original history changed');end if;
 select count(*) into n from ((select * from e30_preserved_hello_cfg minus select * from hello_config) union all(select * from hello_config minus select * from e30_preserved_hello_cfg));
 if n<>0 then raise_application_error(-20414,'Hello config changed');end if;
 select count(*) into n from ((select * from e30_preserved_world_cfg minus select * from world_config) union all(select * from world_config minus select * from e30_preserved_world_cfg));
 if n<>0 then raise_application_error(-20415,'World config changed');end if;
 select count(*) into n from apex_application_page_buttons where application_id=830001 and page_id=1 and button_name='CREATE_GREETING' and label='Save partner greeting';
 if n<>1 then raise_application_error(-20416,'transferred page control missing');end if;
 dbms_output.put_line('E30_NATIVE_PATCH_SINGLE_BROWSER_GREETING_AND_PRESERVATION_PASS');
end;
/
