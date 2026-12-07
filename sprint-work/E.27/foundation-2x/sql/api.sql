create or replace package foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list);
end;
/
create or replace package body foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list) is begin
if t is null or t<>'greeting' or names.count<>1 or names(1) is null then raise_application_error(-20103,'template and one name required'); end if;
save_message(i,format_message(names(1)),t,names(1));
end;
end;
/
