set serveroutput on
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback

declare
    override_count number;
    original_id greeting_history.greeting_id%type;
    accepted_id world_entries.entry_id%type;
    rejected_id world_entries.entry_id%type;
    saved_id greeting_history.greeting_id%type;
    saved_text greeting_history.greeting_text%type;
    matches number;
    before_count number;
begin
    select count(*) into override_count from world_name_policy;
    if override_count <> 0 then
        raise_application_error(-20430, 'Expected a fresh policy table without an override');
    end if;

    select min(greeting_id) into original_id
      from greeting_history where greeting_text = 'Hello World';
    if original_id is null then
        raise_application_error(-20431, 'The baseline Hello World row is missing');
    end if;

    select count(*) into before_count from greeting_history;
    savepoint before_boundary;

    insert into world_entries (entry_text) values (rpad('A', 80, 'A'))
        returning entry_id into accepted_id;
    insert into world_entries (entry_text) values (rpad('B', 81, 'B'))
        returning entry_id into rejected_id;

    lab_runtime.record_greeting_with_id(saved_text, saved_id, p_world_id => accepted_id);
    select count(*) into matches from greeting_history
     where greeting_id = saved_id and world_entry_id = accepted_id
       and world_text = rpad('A', 80, 'A');
    if matches <> 1 then
        raise_application_error(-20432, 'The 80-character name did not produce its exact history row');
    end if;

    begin
        lab_runtime.record_greeting_with_id(saved_text, saved_id, p_world_id => rejected_id);
        raise_application_error(-20433, 'The 81-character name was accepted');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;

    select count(*) into matches from greeting_history;
    if matches <> before_count + 1 then
        raise_application_error(-20434, 'Rejection wrote unexpected greeting history');
    end if;

    insert into world_name_policy (policy_id, name_limit) values (1, 79);
    begin
        lab_runtime.record_greeting_with_id(saved_text, saved_id, p_world_id => accepted_id);
        raise_application_error(-20436, 'The package ignored the 79-character override');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;

    rollback to before_boundary;
    select count(*) into matches from greeting_history;
    if matches <> before_count then
        raise_application_error(-20435, 'The boundary check left greeting history behind');
    end if;
    dbms_output.put_line('E30_NAME_LIMIT_PASS: 80 saved, 81 refused, boundary rows rolled back');
end;
/
exit success
