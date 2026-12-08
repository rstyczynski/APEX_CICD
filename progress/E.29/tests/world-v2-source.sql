create or replace procedure world_consumer(p_request varchar2) as begin
 e29_bridge.template_write('World',p_request,'configured-greeting',sys.odcivarchar2list('World'));
end;
/
project export -objects E29_AUTHOR.WORLD_CONSUMER
