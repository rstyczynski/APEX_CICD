create or replace package foundation as
procedure legacy_write(i number,msg varchar2);
end;
/
create or replace package body foundation as
procedure legacy_write(i number,msg varchar2) is begin save_message(i,msg,'literal',msg); end;
end;
/
