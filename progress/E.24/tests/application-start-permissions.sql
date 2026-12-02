insert into country_permissions values ('E24_USER','PL','Y');
commit;
select name,display_name,plugin_type from apex_appl_plugins where application_id=812103 order by name;
