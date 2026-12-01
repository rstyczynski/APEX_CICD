create or replace package test_secure_greetings as
 --%suite(Secure greeting requests)
 --%suitepath(e6.requests)
 --%rollback(manual)

 --%beforeeach
 procedure setup;
 --%aftereach
 procedure cleanup;
 --%test(Creates one expected request and audit pair)
 procedure creates_pair;
 --%test(Invalid input makes no writes)
 procedure invalid_input;
 --%test(Missing APEX context makes no writes)
 procedure missing_context;
 --%test(Wrong application context makes no writes)
 procedure wrong_application;
 --%test(Mismatched country makes no writes)
 procedure mismatch;
 --%test(Denied country makes no writes)
 procedure denied;
 --%test(Duplicate preserves original rows)
 procedure duplicate_request;
end;
/
create or replace package body test_secure_greetings as
 procedure setup is
 begin
  delete from greeting_audit; delete from greeting_requests; delete from caller_markers; commit;
  apex_session.create_session(p_app_id=>812103,p_page_id=>1,p_username=>user);
  apex_util.set_session_state('P1_COUNTRY','PL');
 end;
 procedure cleanup is
 begin
  rollback;
  if apex_application.g_instance is not null then apex_session.delete_session(apex_application.g_instance); end if;
  delete from greeting_audit; delete from greeting_requests; delete from caller_markers; commit;
 end;
 procedure empty_rows is n number;
 begin select count(*) into n from greeting_requests; ut.expect(n).to_equal(0);
 select count(*) into n from greeting_audit; ut.expect(n).to_equal(0); end;
 procedure rejected(k varchar2,c varchar2,t varchar2,expected number) is code number:=0;
 begin
  begin secure_greetings.submit_request(k,c,t); exception when others then code:=sqlcode; end;
  ut.expect(code).to_equal(expected); empty_rows;
 end;
 procedure creates_pair is n number;txt varchar2(200);who varchar2(255);country varchar2(2);
 begin
  secure_greetings.submit_request('PAIR','PL','  World  ');
  select count(*) into n from greeting_requests r join greeting_audit a on a.country_code=r.country_code and a.request_key=r.request_key and a.actor=r.actor;
  ut.expect(n).to_equal(1);
  select greeting_text,actor,country_code into txt,who,country from greeting_requests where request_key='PAIR';
  ut.expect(txt).to_equal('Hello World'); ut.expect(who).to_equal(user);ut.expect(country).to_equal('PL');
 end;
 procedure invalid_input is begin rejected('INVALID','PL','   ',-20410); end;
 procedure missing_context is begin apex_session.delete_session(apex_application.g_instance);apex_application.g_flow_id:=null;apex_application.g_instance:=null;rejected('MISSING','PL','World',-20400);end;
 procedure wrong_application is begin apex_application.g_flow_id:=812104;rejected('WRONG-APP','PL','World',-20400);apex_application.g_flow_id:=812103;end;
 procedure mismatch is begin rejected('MISMATCH','DE','World',-20401);end;
 procedure denied is begin apex_util.set_session_state('P1_COUNTRY','DE');rejected('DENIED','DE','World',-20402);end;
 procedure duplicate_request is n number;code number:=0;txt varchar2(200);
 begin secure_greetings.submit_request('DUP','PL','Original');
 begin secure_greetings.submit_request('DUP','PL','Changed');exception when others then code:=sqlcode;end;
 ut.expect(code).to_equal(-20403);select count(*) into n from greeting_requests;ut.expect(n).to_equal(1);
 select greeting_text into txt from greeting_requests where request_key='DUP';ut.expect(txt).to_equal('Hello Original');
 select count(*) into n from greeting_audit;ut.expect(n).to_equal(1);
 end;
end;
/
create or replace package test_secure_transactions as
 --%suite(Caller transaction ownership)
 --%suitepath(e6.requests)
 --%rollback(manual)

 --%beforeeach
 procedure setup;
 --%aftereach
 procedure cleanup;
 --%test(Second write failure preserves earlier caller work)
 procedure second_write_failure;
 --%test(Caller rollback removes successful writes)
 procedure caller_rollback;
end;
/
create or replace package body test_secure_transactions as
 procedure setup is begin test_secure_greetings.setup;end;
 procedure cleanup is begin test_secure_greetings.cleanup;end;
 procedure second_write_failure is n number;code number:=0;
 begin
  insert into caller_markers values ('earlier caller work');
  begin secure_greetings.submit_request('FAIL-AUDIT','PL','World');exception when others then code:=sqlcode;end;
  ut.expect(code).to_equal(-20921);
  select count(*) into n from greeting_requests where request_key='FAIL-AUDIT';ut.expect(n).to_equal(0);
  select count(*) into n from greeting_audit where request_key='FAIL-AUDIT';ut.expect(n).to_equal(0);
  select count(*) into n from caller_markers where value='earlier caller work';ut.expect(n).to_equal(1);
 end;
 procedure caller_rollback is n number;
 begin secure_greetings.submit_request('ROLLBACK','PL','World');rollback;
 select count(*) into n from greeting_requests where request_key='ROLLBACK';ut.expect(n).to_equal(0);
 select count(*) into n from greeting_audit where request_key='ROLLBACK';ut.expect(n).to_equal(0);
 end;
end;
/
