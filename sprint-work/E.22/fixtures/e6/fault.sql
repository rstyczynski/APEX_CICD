create or replace trigger test_audit_failure before insert on greeting_audit for each row
begin
 if :new.request_key='FAIL-AUDIT' then raise_application_error(-20921,'E21 injected second-write failure');end if;
end;
/
