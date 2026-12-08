set serveroutput on
create table e29_visual_preserved_history as select * from greeting_history;
create table e29_visual_preserved_hello_cfg as select * from hello_config;
create table e29_visual_preserved_world_cfg as select * from world_config;
select count(*) visual_original_history_rows from e29_visual_preserved_history;
begin dbms_output.put_line('E29_VISUAL_PAGE_BASELINE_PRESERVED');end;
/
