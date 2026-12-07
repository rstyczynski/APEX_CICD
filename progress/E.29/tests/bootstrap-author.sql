set sqlblanklines on
@/Users/rstyczynski/projects/APEX_CICD/db/changes/001-foundation.sql
@/Users/rstyczynski/projects/APEX_CICD/db/changes/002-foundation-runtime.sql
@/Users/rstyczynski/projects/APEX_CICD/db/changes/003-hello.sql
@/Users/rstyczynski/projects/APEX_CICD/db/changes/004-world.sql
@/Users/rstyczynski/projects/APEX_CICD/db/changes/005-hello-1.0.1.sql
update lab_state set state='ready',reason='E29 isolated complete baseline';
commit;
insert into hello_entries(entry_text) values('Hello');
insert into world_entries(entry_text) values('World');
update hello_config set default_entry_id=(select min(entry_id) from hello_entries);
update world_config set default_entry_id=(select min(entry_id) from world_entries);
commit;
begin
 apex_application_install.set_workspace('E1_DEV_C');
 apex_application_install.set_schema('E29_AUTHOR');
 apex_application_install.set_application_id(829001);
 apex_application_install.set_application_alias('E29-HELLO-WORLD');
 apex_application_install.generate_offset;
end;
/
@input-apex/install.sql
