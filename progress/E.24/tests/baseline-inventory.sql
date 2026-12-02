set pagesize 100 linesize 200
select application_id,application_name,workspace,owner from apex_applications where application_id=812103;
select page_id,page_name,page_alias from apex_application_pages where application_id=812103 order by page_id;
select file_name,dbms_lob.getlength(file_content) bytes,rawtohex(dbms_crypto.hash(file_content,4)) sha256 from apex_application_static_files where application_id=812103 order by file_name;
select theme_number,theme_name from apex_application_themes where application_id=812103;
select count(*) custom_plugins from apex_appl_plugins where application_id=812103;
select count(*) translations from apex_application_trans_map where primary_application_id=812103;
select ut.version() utplsql_version from dual;
select name,line,text from user_errors;
