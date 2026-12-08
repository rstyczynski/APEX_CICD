merge into e29_greeting_details d using greeting_history h on(d.greeting_id=h.greeting_id)
when not matched then insert(greeting_id,template_name,parameters_json,greeting_text)
 values(h.greeting_id,'literal',json_object('message' value h.greeting_text returning clob),h.greeting_text);
declare n number; begin
 select count(*) into n from greeting_history h full outer join e29_greeting_details d on d.greeting_id=h.greeting_id where h.greeting_id is null or d.greeting_id is null or h.greeting_text<>d.greeting_text;
 if n<>0 then raise_application_error(-20273,'Foundation backfill mismatch'); end if;
 update lab_components set version='2.0.0' where component='Foundation' and version='1.1.0';
 if sql%rowcount<>1 then raise_application_error(-20274,'unexpected Foundation starting version'); end if;
end;
/
commit;
