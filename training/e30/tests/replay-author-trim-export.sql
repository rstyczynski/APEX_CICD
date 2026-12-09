create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||trim(p_name);
end;
/
project export -objects FORMAT_MESSAGE -schemas E30_AUTHOR_REPLAY
