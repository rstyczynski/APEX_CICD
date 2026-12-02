set serveroutput on
declare
 report clob;
 executed number;
 rejected number;
begin
 dbms_lob.createtemporary(report,true);
 for r in (select column_value line from table(ut.run(a_paths=>ut_varchar2_list(user||':e5.entries',user||':e6.requests'),a_reporter=>ut_junit_reporter()))) loop
  dbms_lob.writeappend(report,length(r.line||chr(10)),r.line||chr(10));
 end loop;
 select count(*) into executed from xmltable('//testcase' passing xmltype(report));
 select count(*) into rejected from xmltable('//testcase[failure or error or skipped]' passing xmltype(report));
 dbms_output.put_line(dbms_lob.substr(report,32767,1));
 dbms_output.put_line('Native executed tests: '||executed||'; failed/errored/skipped: '||rejected);
 if executed<>15 or rejected<>0 then raise_application_error(-20005,'Native behavioral test count or outcomes failed');end if;
 dbms_lob.freetemporary(report);
end;
/
