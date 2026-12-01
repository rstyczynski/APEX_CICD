'use strict';
// Trusted platform setup only; Actions exposes each operation as a named step.
const fs=require('node:fs'),path=require('node:path'),{exec,hash}=require('../lib/core.cjs');
const temp=process.env.RUNNER_TEMP,container=process.env.ORACLE_CONTAINER||'e21-db',mode=process.argv[2];
function sql(body){const out=exec('docker',['exec','-i',container,'sqlplus','-s','/ as sysdba'],{input:'whenever sqlerror exit failure\nset define off verify off echo off\nalter session set container=FREEPDB1;\n'+body+'\nexit\n',timeout:2400000});if(/^\s*(ORA-|PLS-|SP2-)/m.test(out))throw Error(out.slice(-2000));console.log(out);}
if(mode==='download'){
 const archive=path.join(temp,'apex.zip');exec('curl',['--fail','--location','--retry','3','https://download.oracle.com/otn_software/apex/apex_24.2.zip','-o',archive],{timeout:300000});
 if(hash(fs.readFileSync(archive))!=='a7ad0ba94f70b2d581f7dde97fe27cd07afc98c32ecc146d89fd70cce9b76456')throw Error('APEX checksum mismatch');
 exec('unzip',['-q',archive,'-d',path.join(temp,'apex-install')]);exec('docker',['cp',path.join(temp,'apex-install/apex'),container+':/tmp/apex']);exec('docker',['exec','--user','root',container,'chown','-R','oracle:oinstall','/tmp/apex']);
}else if(mode==='install'){
 const out=exec('docker',['exec','-i','--workdir','/tmp/apex',container,'sqlplus','-s','/ as sysdba'],{input:'whenever sqlerror exit failure\nalter session set container=FREEPDB1;\n@apexins.sql SYSAUX SYSAUX TEMP /i/\nexit\n',timeout:2400000});console.log(out);
 if(/^\s*(ORA-|PLS-|SP2-)/m.test(out))throw Error('APEX installation diagnostic');
}else if(mode==='application'){
 exec('docker',['cp',path.join(__dirname,'application.sql'),container+':/tmp/e21-application.sql']);
 sql("create user E21_APP no authentication quota 30m on users;\ngrant create session,create table,create procedure,create view,create trigger to E21_APP;\nbegin apex_instance_admin.add_workspace(p_workspace=>'E21_APP',p_primary_schema=>'E21_APP');end;\n/\nalter session set current_schema=E21_APP;\nbegin apex_application_install.set_workspace('E21_APP');apex_application_install.set_schema('E21_APP');apex_application_install.set_application_id(812103);apex_application_install.generate_offset;apex_application_install.set_application_alias('E21-CONTRACTS');end;\n/\n@/tmp/e21-application.sql");
}else throw Error('Unknown platform setup operation');
