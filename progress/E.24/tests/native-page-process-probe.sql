set serveroutput on
DECLARE
 code varchar2(32767); params apex_exec.t_parameters; n number; sid number;
BEGIN
 select count(*) into n from greeting_requests where request_key='E24-PROCESS-PROBE';
 if n<>0 then raise_application_error(-20001,'Probe key collision');end if;
 apex_session.create_session(p_app_id=>812103,p_page_id=>1,p_username=>'E24_USER');
 sid:=apex_application.g_instance;
 select process_source into code from apex_application_page_proc where application_id=812103 and page_id=1 and process_name='Submit country greeting';
 apex_util.set_session_state('P1_REQUEST_KEY','E24-PROCESS-PROBE');
 apex_util.set_session_state('P1_COUNTRY','PL');
 apex_util.set_session_state('P1_TEXT','native process probe');
 apex_exec.execute_plsql(p_plsql_code=>code,p_auto_bind_items=>true,p_sql_parameters=>params);
 select count(*) into n from greeting_requests where request_key='E24-PROCESS-PROBE' and greeting_text='Hello native process probe' and actor='E24_USER';
 if n<>1 then raise_application_error(-20001,'Actual deployed page process did not create its expected greeting');end if;
 rollback;
 apex_session.delete_session(sid);
 select count(*) into n from greeting_requests where request_key='E24-PROCESS-PROBE';
 if n<>0 then raise_application_error(-20001,'Probe row not rolled back');end if;
 dbms_output.put_line('PASS actual deployed page PL/SQL through native APEX_EXEC, native item binding, expected greeting and rollback');
EXCEPTION WHEN OTHERS THEN
 rollback;
 if sid is not null then apex_session.delete_session(sid);end if;
 raise;
END;
/
