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
