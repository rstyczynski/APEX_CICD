set serveroutput on
select component,version,maintenance,systimestamp observed_at from e29_consumers order by component;
declare n number; begin
 select count(*) into n from e29_consumers where maintenance=0 and ((component='Hello' and version='2.0.0') or(component='World' and version='1.1.0'));
 if n<>2 then raise_application_error(-20240,'mixed installed versions missing'); end if;
 hello_consumer('mixed-hello');world_consumer('mixed-world');commit;
 if e29_bridge.read_message('mixed-hello')<>'Hello World' or e29_bridge.read_message('mixed-world')<>'Hello World' then raise_application_error(-20241,'mixed readback'); end if;
 select count(*) into n from e29_requests where (request_id='mixed-hello' and contract='template') or(request_id='mixed-world' and contract='legacy');
 if n<>2 then raise_application_error(-20242,'mixed API paths not observed'); end if;
 dbms_output.put_line('E29_MIXED_2_AND_1_1_READ_WRITE_PASS');
end;
/

set serveroutput on
begin
 update e29_consumers set maintenance=1 where component='World' and version='1.1.0' and maintenance=0;
 if sql%rowcount<>1 then raise_application_error(-20229,'unexpected starting component state'); end if;
 commit;
end;
/
select component,version,maintenance,systimestamp observed_at from e29_consumers order by component;
begin begin world_consumer('must-be-rejected-world'); raise_application_error(-20230,'maintenance bypass'); exception when others then if sqlcode<>-20201 then raise; end if; dbms_output.put_line('MIGRATING_World_REJECTED_AS_EXPECTED'); end; end;
/
