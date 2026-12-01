create table hello_entries (
 entry_id number generated always as identity primary key,
 entry_text varchar2(100 char) not null,
 active char(1) default 'Y' not null check(active in ('Y','N')),
 constraint hello_text_valid check(length(trim(entry_text)) between 1 and 100)
);
insert into hello_entries(entry_text,active) values ('unrelated sentinel','Y');
commit;
