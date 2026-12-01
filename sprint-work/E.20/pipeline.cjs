'use strict';
// Small source/observation checks. GitHub Actions owns execution order.
const fs=require('node:fs'),crypto=require('node:crypto'),{spawnSync}=require('node:child_process');
const f=process.env.FEATURE;
if(!/^[ABC]$/.test(f))throw Error('invalid feature');
function must(ok,msg){if(!ok)throw Error(msg);}
if(process.argv[2]==='source'){
 const d=JSON.parse(fs.readFileSync('declarations.json','utf8')),all=Object.values(d).flatMap(x=>x.tables);
 must(new Set(all).size===all.length,'overlapping table declarations');
 must(d[f].tables.length===1&&d[f].tables[0]===`E20_OWNER.FEATURE_${f}`,'unexpected table set');
 const config=JSON.parse(fs.readFileSync('.dbtools/project.config.json','utf8'));
 must(config.sqlcl.version==='25.4.1.0','project version mismatch');
 const app=d[f].application,src=fs.readFileSync(`src/database/e20_owner/apex_apps/f${app}/f${app}.sql`,'utf8');
 must(src.includes(`feature_${f}`)||src.includes(`feature_${f.toLowerCase()}`),'UI does not query owned table');
 must(src.includes('feature_note'),'UI missing feature column');
 const file=`dist/releases/next/changes/feature-${f.toLowerCase()}/e20_owner/tables/feature_${f.toLowerCase()}.sql`,sql=fs.readFileSync(file,'utf8');
 must(/alter table/i.test(sql)&&/feature_note/i.test(sql)&&sql.includes(`${f} shipped`),'missing native executable feature migration');
 const tables=[...sql.matchAll(/alter table\s+(?:e20_owner\.)?(feature_[abc])/ig)].map(x=>x[1].toUpperCase());
 must(tables.length>0&&tables.every(x=>x===`FEATURE_${f}`),'migration exceeds declared table set');
 fs.writeFileSync('source-receipt.json',JSON.stringify({feature:f,source:process.env.GITHUB_SHA,run:process.env.GITHUB_RUN_ID,migration:file,sha256:crypto.createHash('sha256').update(sql).digest('hex'),ui_source:true,tables:d[f].tables},null,2));
 console.log('PASS declared table, native migration and matching APEX query source');
}else if(process.argv[2]==='database'){
 const sql=`whenever sqlerror exit failure rollback\nalter session set container=FREEPDB1;\nset serveroutput on\ndeclare n number; s varchar2(80);begin\nselect count(*) into n from dba_tab_columns where owner='E20_OWNER' and column_name='FEATURE_NOTE';if n<>1 then raise_application_error(-20020,'other feature changed');end if;\nselect feature_note into s from E20_OWNER.feature_${f} where id=1 and message='retained ${f}';if s<>'${f} shipped' then raise_application_error(-20020,'wrong feature value');end if;\n`+'ABC'.split('').map(x=>`select count(*) into n from E20_OWNER.feature_${x} where id=1 and message='retained ${x}';if n<>1 then raise_application_error(-20020,'lost ${x}');end if;`).join('\n')+`\ndbms_output.put_line('PASS feature ${f} query, owned migration and all retained rows');end;\n/\nexit\n`;
 const p=spawnSync('docker',['exec','-i','e20','sqlplus','-s','/ as sysdba'],{input:sql,encoding:'utf8'}),out=(p.stdout||'')+(p.stderr||'');
 fs.writeFileSync('database.log',out);console.log(out);
 must(p.status===0&&!/ORA-\d{5}|PLS-\d{5}|SP2-\d+/.test(out)&&out.includes(`PASS feature ${f} query`),'actual Oracle feature verification failed');
 fs.writeFileSync('database-receipt.json',JSON.stringify({feature:f,source:process.env.GITHUB_SHA,run:process.env.GITHUB_RUN_ID,retained_rows:3,changed_tables:[`E20_OWNER.FEATURE_${f}`],observed_note:`${f} shipped`,apex_browser:false},null,2));
}else throw Error('unknown check');
