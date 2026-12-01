set sqlformat csv
set feedback off
select 'A' feature,id,message from feature_a union all select 'B',id,message from feature_b union all select 'C',id,message from feature_c order by feature,id;
