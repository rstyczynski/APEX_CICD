set serveroutput on
declare n number; begin
 select count(*) into n from e29_consumers where component='World' and version='1.1.0' and maintenance=1;
 if n<>1 then raise_application_error(-20231,'interrupted route escaped rollback'); end if;
 select count(*) into n from e29_migrations where component='World';
 if n<>0 then raise_application_error(-20232,'partial journal escaped rollback'); end if;
 dbms_output.put_line('E29_WORLD_INTERRUPTION_ROLLBACK_PASS');
end;
/
