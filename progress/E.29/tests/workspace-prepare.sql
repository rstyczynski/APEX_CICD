whenever sqlerror exit failure rollback
alter session set container=FREEPDB1;
begin
 apex_instance_admin.add_schema(p_workspace=>'E1_DEV_C',p_schema=>'E29_AUTHOR');
 apex_instance_admin.add_schema(p_workspace=>'E1_DEV_C',p_schema=>'E29_TARGET');
end;
/
select workspace_id,workspace from apex_workspaces where workspace='E1_DEV_C';
exit
