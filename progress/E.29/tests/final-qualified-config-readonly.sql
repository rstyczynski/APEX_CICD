set serveroutput on
select component,version from lab_components order by component;
select component,version,maintenance from e29_consumers order by component;
select * from hello_config;
select * from world_config;
declare n number;begin
 select count(*) into n from ((select * from e29_preserved_hello_config minus select * from hello_config) union all (select * from hello_config minus select * from e29_preserved_hello_config));
 if n<>0 then raise_application_error(-20401,'Hello configuration changed');end if;
 select count(*) into n from ((select * from e29_preserved_world_config minus select * from world_config) union all (select * from world_config minus select * from e29_preserved_world_config));
 if n<>0 then raise_application_error(-20402,'World configuration changed');end if;
 dbms_output.put_line('E29_FINAL_CONFIG_EQUALITY_READONLY_PASS');
end;
/
