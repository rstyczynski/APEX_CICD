"""One baseline author setup operation, before any feature work. Refuses existing tables."""
import argparse,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser();p.add_argument('author',choices=list('ABC'));p.add_argument('--print',action='store_true',dest='show');a=p.parse_args()
template=ROOT/'sprint-work/E.19/application.sql';page=ROOT/'sprint-work/E.20/feature-page.sql'
body=(ROOT/'sprint-work/E.20/baseline.sql').read_text()
for n,letter in enumerate('ABC',820201):
 body+=f"\nbegin apex_application_install.clear_all;apex_application_install.set_workspace('E20');apex_application_install.set_schema('E20_OWNER');apex_application_install.set_application_id({n});apex_application_install.set_application_alias('E20-{letter}');apex_application_install.set_application_name('E.20 Feature {letter}');apex_application_install.set_offset({n}000000);end;\n/\n@{template}\n@{page} {n} {letter} baseline \"'baseline'\"\n"
for letter in 'ABC':body+=f"insert into feature_{letter} values(1,'retained {letter}');\n"
body+='commit;\n'
if a.show:print(body)
else:subprocess.run(['python3',str(ROOT/'sprint-work/E.20/lab.py'),'sql',a.author,'baseline-'+a.author],input=body,text=True,check=True)
