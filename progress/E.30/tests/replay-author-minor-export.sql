create or replace function greeting_limit return number is
begin
return 80;
end;
/

create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/

project export -objects GREETING_LIMIT,FORMAT_MESSAGE -schemas E30_AUTHOR_REPLAY
