set serveroutput on
set pagesize 100 linesize 200
select page_id,page_name,page_alias,page_title from apex_application_pages where application_id=812103 and page_id in (1,10) order by page_id;
select file_name,dbms_lob.getlength(file_content) bytes,rawtohex(dbms_crypto.hash(file_content,4)) sha256 from apex_application_static_files where application_id=812103 and file_name='fidelity-probe.bin';
@qualification/target-check.sql
