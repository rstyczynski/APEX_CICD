-- liquibase formatted sql
-- changeset E20_OWNER:1796111472936 stripComments:false  logicalFilePath:release-ac/e20_owner/tables/feature_c.sql
-- sqlcl_snapshot src/database/e20_owner/tables/feature_c.sql:fad760d7db859cf6ed8aebf8276148324d555bc2:e6b3e2c3ff49539856fb1bfa403f58c86a6e9f6e:alter

alter table e20_owner.feature_c add (
    feature_note varchar2(80) default 'C shipped' not null enable
)
/

