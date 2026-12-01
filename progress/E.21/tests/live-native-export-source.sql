create or replace 
package E21_FMT_1B4596.hello_entry_api authid definer as
  function validation_error(p_text varchar2) return varchar2;
  procedure create_entry(p_text varchar2, p_active varchar2 default 'Y', p_id out number);
end hello_entry_api;
/



-- sqlcl_snapshot {"hash":"7048343707d5521d7b6f891c818c46627f3e8326","type":"PACKAGE_SPEC","name":"HELLO_ENTRY_API","schemaName":"E21_FMT_1B4596","sxml":""}