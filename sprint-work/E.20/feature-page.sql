-- Authored APEX component import recipe, applied after the unchanged seed application.
-- &1: fixed application ID. &2: A, B or C. &3: baseline or feature.
set define on
begin
 apex_application_install.clear_all;
 apex_application_install.set_workspace('E20');
 apex_util.set_workspace(p_workspace=>'E20');
 wwv_flow_imp.import_begin(p_version_yyyy_mm_dd=>'2024.11.30',p_release=>'24.2.0',p_default_workspace_id=>8202000000000000,p_default_application_id=>&1,p_default_id_offset=>0,p_default_owner=>'E20_OWNER');
 wwv_flow_imp_page.remove_page(p_flow_id=>&1,p_page_id=>1);
 wwv_flow_imp_page.create_page(p_id=>1,p_name=>'Feature &2',p_alias=>'HOME',p_step_title=>'E.20 Feature &2',p_autocomplete_on_off=>'OFF',p_page_template_options=>'#DEFAULT#',p_protection_level=>'C');
 wwv_flow_imp_page.create_page_plug(p_id=>wwv_flow_imp.id(&1.01),p_plug_name=>'Feature &2 — &3',p_region_template_options=>'#DEFAULT#',p_plug_template=>4501440665235496320,p_plug_display_sequence=>10,p_plug_display_point=>'BODY',p_plug_source_type=>'NATIVE_PLSQL',p_plug_source=>q'~begin for r in (select id,message,&4 as note from feature_&2 order by id) loop sys.htp.p('<p>Feature &2 · row '||r.id||': '||apex_escape.html(r.message)||' · '||apex_escape.html(r.note)||'</p>'); end loop; end;~');
 wwv_flow_imp.import_end;
 commit;
end;
/
set define off
