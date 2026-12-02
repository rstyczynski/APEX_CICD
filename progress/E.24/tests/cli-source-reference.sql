set serveroutput on
@src/database/e24_owner/tables/country_permissions.sql
@src/database/e24_owner/tables/greeting_audit.sql
@src/database/e24_owner/tables/greeting_requests.sql
@src/database/e24_owner/tables/hello_entries.sql
@src/database/e24_owner/package_specs/greeting_contract.sql
@src/database/e24_owner/package_specs/hello_entry_api.sql
@src/database/e24_owner/package_specs/secure_greetings.sql
@src/database/e24_owner/package_bodies/greeting_contract.sql
@src/database/e24_owner/package_bodies/hello_entry_api.sql
@src/database/e24_owner/package_bodies/secure_greetings.sql
@src/database/e24_owner/ref_constraints/greeting_audit.e24_owner.greeting_requests.sql
select name,line,text from user_errors order by name,sequence;
declare n number; begin select count(*) into n from user_errors;if n<>0 then raise_application_error(-20001,'Independent committed-source reference did not compile');end if;end;
/
