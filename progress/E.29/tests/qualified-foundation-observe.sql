set serveroutput on
select component,version from lab_components order by component;
select component,version,maintenance from e29_consumers order by component;
select count(*) greeting_rows from greeting_history;
select count(*) representation_rows from e29_greeting_details;
declare n number; begin
 select count(*) into n from lab_components where component='Foundation' and version='2.0.0';
 if n<>1 then raise_application_error(-20281,'Foundation 2 not installed'); end if;
 select count(*) into n from e29_consumers where version='1.1.0' and maintenance=0;
 if n<>2 then raise_application_error(-20282,'consumer moved before its window'); end if;
 select count(*) into n from greeting_history h full outer join e29_greeting_details d on d.greeting_id=h.greeting_id where h.greeting_id is null or d.greeting_id is null or d.greeting_text<>h.greeting_text;
 if n<>0 then raise_application_error(-20283,'Foundation representations differ'); end if;
 select count(*) into n from (select * from e29_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20284,'Foundation changed original history'); end if;
 select count(*) into n from e29_requests where request_id like 'foundation-%' and contract='legacy';
 if n<>80 then raise_application_error(-20285,'legacy expansion workload incomplete'); end if;
 dbms_output.put_line('REAL_FOUNDATION_2_SCHEMA_API_EXPANSION_LEGACY_CONSUMERS_PASS');
end;
/
