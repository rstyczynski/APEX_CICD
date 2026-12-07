begin foundation.template_write(1,'greeting',sys.odcivarchar2list('World')); commit; end;
/
declare s varchar2(100); n number; begin
select message into s from history where id=1;
if s<>'Hello World' then raise_application_error(-20207,'line contract failed'); end if;
select count(*) into n from details where id=1;
if n<>1 then raise_application_error(-20208,'detail missing'); end if;
dbms_output.put_line('LINE_2_PASS'); end;
/
begin
begin foundation.template_write(2,'invalid',sys.odcivarchar2list('World')); raise_application_error(-20209,'invalid template accepted');
exception when others then if sqlcode<>-20103 then raise; end if; end;
end;
/
