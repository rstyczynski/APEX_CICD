-- Prepared assertion: run only after one actual browser submission and history refresh.
set serveroutput on
select greeting_id,greeting_text from greeting_history order by greeting_id;
declare n number;begin
 select count(*) into n from greeting_history where greeting_text='Hello E29 World review';
 if n<>1 then raise_application_error(-20392,'expected one exact browser greeting');end if;
 select count(*) into n from greeting_history;
 if n<>2 then raise_application_error(-20393,'visual browser history count mismatch');end if;
 select count(*) into n from (select * from e29_visual_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20394,'visual original history changed');end if;
 select count(*) into n from ((select * from e29_visual_preserved_hello_cfg minus select * from hello_config) union all(select * from hello_config minus select * from e29_visual_preserved_hello_cfg));
 if n<>0 then raise_application_error(-20395,'visual Hello configuration changed');end if;
 select count(*) into n from ((select * from e29_visual_preserved_world_cfg minus select * from world_config) union all(select * from world_config minus select * from e29_visual_preserved_world_cfg));
 if n<>0 then raise_application_error(-20396,'visual World configuration changed');end if;
 dbms_output.put_line('E29_VISUAL_SINGLE_BROWSER_GREETING_AND_PRESERVATION_PASS');
end;
/
