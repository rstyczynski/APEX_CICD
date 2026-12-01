"""E.20 contracts and real evidence verification. Synthetic inputs are unit-only."""
import copy,hashlib,json,os,re,subprocess,sys,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=R/'progress/E.20';W=R/'sprint-work/E.20';T=S/'tests'
def need(ok,msg):
 if not ok:raise RuntimeError(msg)
def read(p):return json.loads(Path(p).read_text())
def sha(data):return hashlib.sha256(data).hexdigest()
def declarations(d):
 need(set(d)==set('ABC'),'three feature declarations required')
 tables=[t for v in d.values() for t in v['tables']]
 need(len(tables)==3 and len(set(tables))==3,'table ownership must be pairwise disjoint')
 for f in 'ABC':need(d[f]['tables']==['E20_OWNER.FEATURE_'+f],'unexpected owned table')
def contract(x):
 need(set(x['features'])==set('ABC'),'missing feature')
 need(x['selected']==['A','C'],'selected release must exclude B')
 for f in 'ABC':
  v=x['features'][f];need(v['pipeline']=='success','missing passing pipeline')
  need(v['stage'].startswith('feature-'+f.lower()+'/'),'missing original native stage')
 need(x['retained'] and x['repeat_run']==0,'retention/repeat incomplete')
def gh(*args,binary=False):return subprocess.check_output(['gh',*args],text=not binary,timeout=60)
def smoke():
 declarations(read(W/'declarations.json'))
 for f in ['lab.py','browser.mjs','pipeline.cjs','feature.yml','feature-page.sql','baseline.sql']:
  need((W/f).is_file(),'missing source '+f)
 need('25.4.1.022.0618' in (W/'lab.py').read_text(),'missing qualified build guard')
 subprocess.run(['node','--check',str(W/'pipeline.cjs')],check=True)
 subprocess.run(['node','--check',str(W/'browser.mjs')],check=True)
 subprocess.run(['actionlint',str(W/'feature.yml')],check=True)
 print('PASS declared table sets, pinned native guard and source/workflow syntax')
def unit():
 d=read(W/'declarations.json');declarations(d)
 b=copy.deepcopy(d);b['B']['tables']=b['A']['tables']
 try:declarations(b)
 except RuntimeError:pass
 else:raise RuntimeError('overlap accepted')
 x={'features':{f:{'pipeline':'success','stage':f'feature-{f.lower()}/e20_owner/tables/feature_{f.lower()}.sql'} for f in 'ABC'},'selected':['A','C'],'retained':True,'repeat_run':0};contract(x)
 cases=[]
 b=copy.deepcopy(x);b['features'].pop('B');cases.append(b)
 b=copy.deepcopy(x);b['selected']=['A','B','C'];cases.append(b)
 b=copy.deepcopy(x);b['features']['A']['stage']='';cases.append(b)
 b=copy.deepcopy(x);b['features']['C']['pipeline']='failure';cases.append(b)
 b=copy.deepcopy(x);b['retained']=False;cases.append(b)
 b=copy.deepcopy(x);b['repeat_run']=1;cases.append(b)
 for b in cases:
  try:contract(b)
  except RuntimeError:continue
  raise RuntimeError('invalid synthetic evidence accepted')
 print('PASS valid synthetic evidence plus seven explicit refusal contracts; no Oracle claim')
def integration():
 x=read(T/'acceptance.json');declarations(read(W/'declarations.json'));contract(x)
 repo='rstyczynski/APEX_CICD_E.20'
 for f,v in x['features'].items():
  run=gh('run','view',v['run'],'-R',repo,'--json','status,conclusion,headSha,jobs')
  r=json.loads(run);need(r['status']=='completed' and r['conclusion']=='success','pipeline not successful '+f)
  need(r['headSha']==v['source'],'wrong pipeline revision '+f)
  steps={s['name']:s['conclusion'] for j in r['jobs'] for s in j['steps']}
  for step in ['Check declared feature source and native staging contract','Apply exact native baseline table migrations and seed retained rows','Apply this branch exact native feature migration','Verify executable feature query and untouched tables','Clean isolated Oracle execution']:need(steps.get(step)=='success','missing pipeline step '+step)
  dest=T/('pipeline-'+f)
  for name in ['source-receipt','database-receipt']:
   receipt=read(dest/(name+'.json'));need(receipt['source']==v['source'] and receipt['run']==v['run'] and receipt['feature']==f,'unbound pipeline receipt')
  native=gh('api',f"repos/{repo}/contents/dist/releases/next/changes/{v['stage']}?ref={v['source']}",'-H','Accept: application/vnd.github.raw+json',binary=True)
  need(sha(native)==v['stage_sha256'],'native migration source mismatch')
  need(read(dest/'source-receipt.json')['sha256']==sha(native),'pipeline tested other migration')
  branch=json.loads(gh('api',f'repos/{repo}/branches/feature-{f.lower()}'))
  need(branch['commit']['sha']==v['source'],'original feature branch changed '+f)
  ui=read(T/f'browser-author-{f.lower()}-{f.lower()}.json');need(ui['authenticated'] and ui['observed'].endswith(f'{f} shipped'),'missing real author UI')
  log=(T/f'author-{f.lower()}-clone-stage.log').read_text();need(re.search(r'Errors:\s*0',log),'native stage not verified')
  (T/f'pipeline-{f}-run.json').write_text(json.dumps(r,indent=2)+'\n')
 archive=T/'e20-1.1.0.zip';need(sha(archive.read_bytes())==x['archive_sha256'],'release archive mismatch')
 with zipfile.ZipFile(archive) as z:
  names=z.namelist()
  for f in ['A','C']:
   p=next(n for n in names if n.endswith('releases/1.1.0/changes/'+x['features'][f]['stage']))
   need(sha(z.read(p))==x['features'][f]['stage_sha256'],'selected stage bytes changed')
  need(not any('/1.1.0/changes/feature-b/' in n for n in names),'deferred stage included')
 for f,expected in [('A','A shipped'),('B','baseline'),('C','C shipped')]:
  for phase in ['selected','repeat']:
   ui=read(T/f'browser-{phase}-i-{f.lower()}.json');need(ui['authenticated'] and ui['observed'].endswith(expected),'wrong real target UI '+f+' '+phase)
 need((T/'retained-before.log').read_bytes()==(T/'retained-after.log').read_bytes()==(T/'retained-repeat.log').read_bytes(),'retained rows changed')
 for f in ['selected-assert.log','repeat-assert.log']:need('PASS selected A/C columns and values' in (T/f).read_text(),'actual target assertion missing')
 need(re.search(r'Run:\s*0\s', (T/'selected-repeat.log').read_text()),'repeat applied changesets')
 print('PASS three actual independent GitHub/Oracle pipelines, native original stages, numbered A/C archive, B exclusion/preservation, real authenticated APEX UI and unchanged data/repeat')
if __name__=='__main__':globals()[sys.argv[1]]()
