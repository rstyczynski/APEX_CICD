declare n number; begin
 select count(*) into n from e29_consumers where component='Hello' and maintenance=1 and version='1.1.0';
 if n<>1 then raise_application_error(-20221,'Hello window not prepared'); end if;
 update e29_consumers set version='2.0.0',maintenance=0 where component='Hello';
 update lab_components set version='2.0.0' where component='Hello';
 insert into e29_migrations values('Hello','2.0.0');
end;
/
commit;
