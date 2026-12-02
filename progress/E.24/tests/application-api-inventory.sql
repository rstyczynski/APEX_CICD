set pagesize 100 linesize 160
select owner,procedure_name from all_procedures where object_name='APEX_APPLICATION_INSTALL' and procedure_name like '%REMOVE%';
select argument_name,data_type,defaulted,position from all_arguments where package_name='APEX_APPLICATION_INSTALL' and object_name='REMOVE_APPLICATION' order by sequence;
