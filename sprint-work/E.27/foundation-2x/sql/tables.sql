create table history(id number primary key, message varchar2(100));
create table details(id number primary key references history(id), template varchar2(20), person varchar2(80));
create table settings(k varchar2(20) primary key,v varchar2(20));
insert into settings values('language','en');
insert into history values(0,'retained greeting');
insert into details values(0,'literal','retained greeting');
commit;
