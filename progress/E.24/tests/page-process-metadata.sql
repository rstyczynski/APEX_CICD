set pagesize 100 linesize 200
select column_name from all_tab_columns where owner='APEX_260200' and table_name='APEX_APPLICATION_PAGE_PROC' and (column_name like '%SOURCE%' or column_name like '%PROCESS%' or column_name like '%POINT%') order by column_id;
select column_name from all_tab_columns where owner='APEX_260200' and table_name='APEX_APPLICATION_PAGE_PROC' and column_name in ('APPLICATION_ID','PAGE_ID');
