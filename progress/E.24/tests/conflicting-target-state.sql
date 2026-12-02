set pagesize 100 linesize 200
select user from dual;
select application_id,workspace,owner from apex_applications where application_id=812103;
select id,author,filename,exectype from databasechangelog where id='INSTALL_e24-qualify';
select table_name from user_tables where table_name in ('HELLO_ENTRIES','GREETING_REQUESTS','GREETING_AUDIT','COUNTRY_PERMISSIONS') order by table_name;
