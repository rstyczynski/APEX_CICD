set sqlformat json
select application_id,application_name,alias,owner,workspace from apex_applications where application_id=812103;
select page_id,page_name,page_alias from apex_application_pages where application_id=812103 order by page_id;
select page_id,item_id,item_name,display_as,region from apex_application_page_items where application_id=812103 order by page_id,item_name;
select page_id,process_id,process_name,process_point,process_type from apex_application_page_proc where application_id=812103 order by page_id,process_name;
select file_name,dbms_lob.getlength(file_content) bytes,rawtohex(dbms_crypto.hash(file_content,4)) sha256 from apex_application_static_files where application_id=812103 order by file_name;
select name,display_name,plugin_type from apex_appl_plugins where application_id=812103 order by name;
