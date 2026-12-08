update e29_consumers set maintenance=0 where component='World' and version='1.1.0';
commit;
select component,version,maintenance from e29_consumers order by component;
