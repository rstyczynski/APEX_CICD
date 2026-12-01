create table feature_a(id number primary key,message varchar2(80));
create table feature_b(id number primary key,message varchar2(80));
create table feature_c(id number primary key,message varchar2(80));

begin apex_application_install.clear_all;apex_application_install.set_workspace('E20');apex_application_install.set_schema('E20_OWNER');apex_application_install.set_application_id(820201);apex_application_install.set_application_alias('E20-A');apex_application_install.set_application_name('E.20 Feature A');apex_application_install.set_offset(820201000000);end;
/
@/Users/rstyczynski/projects/APEX_CICD/sprint-work/E.19/application.sql
@/Users/rstyczynski/projects/APEX_CICD/sprint-work/E.20/feature-page.sql 820201 A baseline "'baseline'"

begin apex_application_install.clear_all;apex_application_install.set_workspace('E20');apex_application_install.set_schema('E20_OWNER');apex_application_install.set_application_id(820202);apex_application_install.set_application_alias('E20-B');apex_application_install.set_application_name('E.20 Feature B');apex_application_install.set_offset(820202000000);end;
/
@/Users/rstyczynski/projects/APEX_CICD/sprint-work/E.19/application.sql
@/Users/rstyczynski/projects/APEX_CICD/sprint-work/E.20/feature-page.sql 820202 B baseline "'baseline'"

begin apex_application_install.clear_all;apex_application_install.set_workspace('E20');apex_application_install.set_schema('E20_OWNER');apex_application_install.set_application_id(820203);apex_application_install.set_application_alias('E20-C');apex_application_install.set_application_name('E.20 Feature C');apex_application_install.set_offset(820203000000);end;
/
@/Users/rstyczynski/projects/APEX_CICD/sprint-work/E.19/application.sql
@/Users/rstyczynski/projects/APEX_CICD/sprint-work/E.20/feature-page.sql 820203 C baseline "'baseline'"
insert into feature_A values(1,'retained A');
insert into feature_B values(1,'retained B');
insert into feature_C values(1,'retained C');
commit;

