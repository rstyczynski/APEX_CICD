-- liquibase formatted sql
-- changeset E20_OWNER:1796111472849 stripComments:false  logicalFilePath:release-ac/e20_owner/tables/feature_a.sql
-- sqlcl_snapshot src/database/e20_owner/tables/feature_a.sql:9a9c0f9703ae17600ce0c7e41375e144dd88ea70:924af600fc8922b06a388ab4c7e5509acbfcdb96:alter

alter table e20_owner.feature_a add (
    feature_note varchar2(80) default 'A shipped' not null enable
)
/

