set pagesize 100 linesize 180
select synonym_name,table_owner,table_name from all_synonyms where synonym_name in ('APEX_APPLICATION_INSTALL','APEX_APPLICATION_ADMIN','APEX_INSTANCE_ADMIN') and owner='PUBLIC';
select owner,object_name,procedure_name from all_procedures where object_name in (select table_name from all_synonyms where synonym_name in ('APEX_APPLICATION_INSTALL','APEX_APPLICATION_ADMIN','APEX_INSTANCE_ADMIN') and owner='PUBLIC') and procedure_name like '%REMOVE%';
