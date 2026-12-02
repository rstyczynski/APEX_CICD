set serveroutput on
select user as target_schema,sys_context('USERENV','CON_NAME') as target_pdb from dual;
declare n number;
begin
 select count(*) into n from greeting_requests r join greeting_audit a on a.country_code=r.country_code and a.request_key=r.request_key and a.actor=r.actor where r.country_code='PL' and r.request_key='E25-UI-01' and r.greeting_text='Hello APEXlang replay' and r.actor='E24_USER';
 if n<>1 then raise_application_error(-20901,'Expected exactly one correct browser request/audit pair');end if;
 select count(*) into n from greeting_requests where request_key='E25-UI-DENIED';
 if n<>0 then raise_application_error(-20902,'Denied browser request persisted');end if;
 select count(*) into n from greeting_audit where request_key='E25-UI-DENIED';
 if n<>0 then raise_application_error(-20903,'Denied browser audit persisted');end if;
 select count(*) into n from apex_application_pages where application_id=812103 and page_id=1 and page_title='E25 replay '||unistr('\2014')||' secure greetings';
 if n<>1 then raise_application_error(-20904,'Expected replay page identity/title');end if;
 dbms_output.put_line('PASS exact allowed browser pair, no duplicate pair, no denied request/audit, replay page identity');
end;
/
