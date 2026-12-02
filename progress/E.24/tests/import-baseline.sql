set define off
@qualification/historical-inputs/fixtures/e5/schema.sql
@qualification/historical-inputs/fixtures/e5/api.sql
@qualification/historical-inputs/fixtures/e6/schema.sql
@qualification/historical-inputs/fixtures/e6/contract.sql
@qualification/historical-inputs/fixtures/e6/api.sql
begin
 apex_application_install.set_workspace('E24_APP');
 apex_application_install.set_schema('E24_OWNER');
 apex_application_install.set_application_id(812103);
 apex_application_install.set_application_alias('E24-QUALIFY');
 apex_application_install.generate_offset;
end;
/
@qualification/historical-inputs/platform/application.sql
set pagesize 100 linesize 200
select application_id,application_name,workspace,owner from apex_applications where application_id=812103;
select page_id,page_name from apex_application_pages where application_id=812103 order by page_id;
select name,type,line,text from user_errors order by name,sequence;
