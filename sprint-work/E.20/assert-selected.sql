set serveroutput on
begin
 declare n number; s varchar2(80);begin
 select count(*) into n from user_tab_columns where table_name in ('FEATURE_A','FEATURE_C') and column_name='FEATURE_NOTE';
 if n<>2 then raise_application_error(-20020,'missing A/C column');end if;
 select count(*) into n from user_tab_columns where table_name='FEATURE_B' and column_name='FEATURE_NOTE';
 if n<>0 then raise_application_error(-20020,'deferred B changed');end if;
 select feature_note into s from feature_a where id=1 and message='retained A';
 if s<>'A shipped' then raise_application_error(-20020,'A value');end if;
 select feature_note into s from feature_c where id=1 and message='retained C';
 if s<>'C shipped' then raise_application_error(-20020,'C value');end if;
 select count(*) into n from feature_b where id=1 and message='retained B';
 if n<>1 then raise_application_error(-20020,'B lost');end if;
 dbms_output.put_line('PASS selected A/C columns and values, deferred B baseline and retained rows');
 end;
end;
/
