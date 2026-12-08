set serveroutput on
select banner_full from v$version;
select version_no from apex_release;
select component,installed,version from lab_components order by component;
select component,version,maintenance from e29_consumers order by component;
select name,line,text from user_source where name in('HELLO_CONSUMER','WORLD_CONSUMER') and type='PROCEDURE' order by name,line;
select application_id,owner,alias,version from apex_applications where application_id=829002;
