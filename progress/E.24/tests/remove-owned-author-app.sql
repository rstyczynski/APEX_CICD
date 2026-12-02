begin
 apex_application_install.set_workspace('E24_APP');
 apex_application_install.set_keep_sessions(false);
 apex_application_install.remove_application(812103);
end;
/
select count(*) author_app_remaining from apex_applications where application_id=812103;
select country_code,request_key,greeting_text,actor from greeting_requests order by request_key;
