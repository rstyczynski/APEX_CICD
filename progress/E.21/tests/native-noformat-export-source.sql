create or replace 
package E21_FMT_4C7F10.hello_entry_api authid definer as
  function validation_error(p_text varchar2) return varchar2;
  procedure create_entry(p_text varchar2, p_active varchar2 default 'Y', p_id out number);
end hello_entry_api;
/



-- sqlcl_snapshot {"hash":"8503597de61b79089731aedf226d544d161d0a17","type":"PACKAGE_SPEC","name":"HELLO_ENTRY_API","schemaName":"E21_FMT_4C7F10","sxml":""}