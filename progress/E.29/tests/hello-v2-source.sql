create or replace procedure hello_consumer(p_request varchar2) as begin
 e29_bridge.template_write('Hello',p_request,'configured-greeting',sys.odcivarchar2list('Hello'));
end;
/
project export -objects E29_AUTHOR.HELLO_CONSUMER
