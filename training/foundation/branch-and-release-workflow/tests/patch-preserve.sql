set serveroutput on
create table e30_preserved_history as select * from greeting_history;
create table e30_preserved_hello_cfg as select * from hello_config;
create table e30_preserved_world_cfg as select * from world_config;
select application_id,owner,alias from apex_applications where application_id=830001;
select page_title from apex_application_pages where application_id=830001 and page_id=1;
select label from apex_application_page_buttons where application_id=830001 and page_id=1 and button_name='CREATE_GREETING';
select greeting_id,greeting_text from greeting_history order by greeting_id;
