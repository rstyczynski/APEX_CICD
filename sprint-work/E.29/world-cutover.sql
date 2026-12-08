declare n number; begin
 select count(*) into n from e29_consumers where component='World' and maintenance=1 and version='1.1.0';
 if n<>1 then raise_application_error(-20220,'World window not prepared'); end if;
 update e29_consumers set version='2.0.0',maintenance=0 where component='World';
 update lab_components set version='2.0.0' where component='World';
 insert into e29_migrations values('World','2.0.0');
end;
/
commit;
