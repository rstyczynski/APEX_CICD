set sqlformat csv
select table_name,column_name,data_type,data_length,nullable from user_tab_columns where table_name in ('FEATURE_A','FEATURE_B','FEATURE_C') order by table_name,column_id;
select 'A' feature,id,message from feature_a union all select 'B',id,message from feature_b union all select 'C',id,message from feature_c order by feature,id;
select id,author,filename,exectype,orderexecuted from databasechangelog order by orderexecuted;
