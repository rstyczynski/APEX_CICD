set serveroutput on
select entry_id,entry_text from hello_entries order by entry_id;
select entry_id,entry_text from world_entries order by entry_id;
declare n number; begin
 select count(*) into n from hello_entries where entry_id=1 and entry_text='Hello';
 if n<>1 then raise_application_error(-20292,'seeded Hello entry changed');end if;
 select count(*) into n from world_entries where entry_id=1 and entry_text='World';
 if n<>1 then raise_application_error(-20293,'seeded World entry changed');end if;
 select count(*) into n from hello_entries where entry_text='Hola';
 if n<>1 then raise_application_error(-20294,'pre-expansion Hola entry lost');end if;
 select count(*) into n from world_entries where entry_text='Mundo';
 if n<>1 then raise_application_error(-20295,'pre-expansion Mundo entry lost');end if;
 select count(*) into n from hello_config where default_entry_id=1;
 if n<>1 then raise_application_error(-20296,'Hello default changed');end if;
 select count(*) into n from world_config where default_entry_id=1;
 if n<>1 then raise_application_error(-20297,'World default changed');end if;
 dbms_output.put_line('SEEDED_AND_PRE_EXPANSION_ENTRY_TEXT_PRESERVATION_PASS');
end;
/
