create or replace package test_entry_preservation as
 --%suite(Rejected operations preserve existing rows)
 --%suitepath(e5.entries)

 --%test(Sentinel remains after blank rejection)
 procedure preserves_sentinel;
end;
/
create or replace package body test_entry_preservation as
 procedure preserves_sentinel is n number;id number;
 begin
 begin hello_entry_api.create_entry('  ','Y',id);exception when others then if sqlcode<>-20320 then raise;end if;end;
 select count(*) into n from hello_entries where entry_text='unrelated sentinel' and active='Y';ut.expect(n).to_equal(1);
 end;
end;
/
