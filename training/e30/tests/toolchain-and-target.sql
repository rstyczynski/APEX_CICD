select version_full from product_component_version where product like 'Oracle Database%';
select sys_context('USERENV','SESSION_USER') session_user from dual;
