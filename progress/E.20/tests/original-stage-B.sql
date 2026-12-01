-- liquibase formatted sql
-- changeset E20_OWNER:1796111311536 stripComments:false  logicalFilePath:feature-b/e20_owner/tables/feature_b.sql
-- sqlcl_snapshot src/database/e20_owner/tables/feature_b.sql:ccd9f0110401c9001b9f71262714724c7048acde:62685862ca20797f118a00f757a777464ee45db3:alter

alter table e20_owner.feature_b add (
    feature_note varchar2(80) default 'B shipped' not null enable
)
/

