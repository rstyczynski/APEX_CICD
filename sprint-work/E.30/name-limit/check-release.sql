set serveroutput on
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback

declare
    baseline_id greeting_history.greeting_id%type;
    entry_id_to_check world_entries.entry_id%type;
    saved_name world_entries.entry_text%type;
    entry_count number;
    history_count number;
    matches number;
begin
    select count(*) into matches from world_name_policy;
    if matches <> 0 then
        raise_application_error(-20430, 'Run this check on the released five-character default without a policy override');
    end if;

    select min(greeting_id), count(*) into baseline_id, history_count
      from greeting_history;
    if baseline_id is null then
        raise_application_error(-20431, 'The baseline greeting is missing');
    end if;
    select count(*) into entry_count from world_entries;
    savepoint before_entry_checks;

    insert into world_entries (entry_text) values ('World')
        returning entry_id into entry_id_to_check;
    begin
        insert into world_entries (entry_text) values ('World!');
        raise_application_error(-20436, 'The five-character default accepted World!');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;
    begin
        update world_entries set entry_text = 'World!' where entry_id = entry_id_to_check;
        raise_application_error(-20437, 'The five-character default accepted a rename to World!');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;
    select entry_text into saved_name from world_entries where entry_id = entry_id_to_check;
    if saved_name <> 'World' then
        raise_application_error(-20438, 'The refused rename changed World');
    end if;

    insert into world_name_policy (policy_id, name_limit) values (1, 80);
    insert into world_entries (entry_text) values (rpad('A', 80, 'A'))
        returning entry_id into entry_id_to_check;
    select entry_text into saved_name from world_entries where entry_id = entry_id_to_check;
    if saved_name <> rpad('A', 80, 'A') then
        raise_application_error(-20432, 'The accepted 80-character World name changed');
    end if;

    begin
        insert into world_entries (entry_text) values (rpad('B', 81, 'B'));
        raise_application_error(-20433, 'The 81-character World name was accepted');
    exception
        when others then
            if sqlcode <> -20305 then
                raise;
            end if;
    end;

    rollback to before_entry_checks;
    select count(*) into matches from world_entries;
    if matches <> entry_count then
        raise_application_error(-20435, 'The verification left World entries behind');
    end if;
    select count(*) into matches from greeting_history;
    if matches <> history_count then
        raise_application_error(-20439, 'The verification changed greeting history');
    end if;
    dbms_output.put_line('E30_NAME_LIMIT_PASS: World saved, World! refused, 80 override saved, 81 refused, changes rolled back');
end;
/
exit success
