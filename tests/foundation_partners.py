"""Small real-Git transfer assertions; SQL execution stays in SQLPlus/Actions."""
import json,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def git(p,*args,ok=True):
 r=subprocess.run(['git','-C',str(p),*args],text=True,capture_output=True)
 if ok and r.returncode:raise AssertionError(r.stderr)
 return r

def unit():
 with tempfile.TemporaryDirectory(prefix='e27-git-') as d:
  a=Path(d)/'sender';b=Path(d)/'receiver';a.mkdir()
  git(a,'init','-b','main');git(a,'config','user.email','fixture@example.invalid');git(a,'config','user.name','E27 fixture')
  (a/'shared.sql').write_text('select 1 from dual;\n');git(a,'add','.');git(a,'commit','-m','baseline')
  git(a,'clone',str(a),str(b));git(b,'config','user.email','fixture@example.invalid');git(b,'config','user.name','E27 fixture');git(b,'remote','rename','origin','partner')
  base=git(b,'rev-parse','HEAD').stdout.strip()
  (a/'shared.sql').write_text('select 2 from dual;\n');git(a,'add','.');git(a,'commit','-m','prerequisite');first=git(a,'rev-parse','HEAD').stdout.strip()
  (a/'unrelated.sql').write_text('select 99 from dual;\n');git(a,'add','.');git(a,'commit','-m','unrelated')
  (a/'shared.sql').write_text('select 3 from dual;\n');git(a,'add','.');git(a,'commit','-m','dependent');second=git(a,'rev-parse','HEAD').stdout.strip()
  git(b,'fetch','partner','main');assert 'select 3' in git(b,'diff','HEAD','partner/main','--','shared.sql').stdout
  assert git(b,'cherry-pick',second,ok=False).returncode!=0
  git(b,'cherry-pick','--abort');assert git(b,'rev-parse','HEAD').stdout.strip()==base
  git(b,'cherry-pick','-x',first,second)
  assert (b/'shared.sql').read_text()=='select 3 from dual;\n' and not (b/'unrelated.sql').exists()
  assert git(b,'rev-list','--count',base+'..HEAD').stdout.strip()=='2'
  log=git(b,'log','--format=%B',base+'..HEAD').stdout
  assert first in log and second in log and '160000' not in git(b,'ls-files','--stage').stdout
 print('PASS real named-remote Git comparison, prerequisite refusal, ordered selective application, attribution and exclusion')

def integration():
 # Check the published fixture bytes independently of hosted workflow conclusions.
 import hashlib,tarfile
 checks=json.loads((ROOT/'progress/E.27/tests/releases.json').read_text())
 for rec in checks:
  with tempfile.TemporaryDirectory(prefix='e27-release-') as d:
   p=Path(d)
   subprocess.run(['gh','release','download',rec['tag'],'--repo',rec['repo'],'--dir',d],check=True)
   archive=p/'foundation-sql.tar.gz'
   assert hashlib.sha256(archive.read_bytes()).hexdigest()==rec['sha256']
   assert (p/'SOURCE_SHA').read_text().strip()==rec['source']
   subprocess.run(['git','clone','--quiet','https://github.com/'+rec['repo']+'.git',str(p/'source')],check=True)
   assert git(p/'source','rev-parse',rec['tag']+'^{commit}').stdout.strip()==rec['source']
   with tarfile.open(archive) as tf:
    assert all(not m.name.startswith('/') and '..' not in Path(m.name).parts and not m.issym() and not m.islnk() for m in tf.getmembers())
    for member in tf.getmembers():
     if member.isfile():
      blob=subprocess.check_output(['git','-C',str(p/'source'),'show',rec['source']+':'+member.name])
      assert tf.extractfile(member).read()==blob,member.name
    tf.extractall(p)
   subprocess.run([sys.executable,str(ROOT/'sprint-work/E.27/verify_fixture.py'),str(p),'released-'+rec['tag']],cwd=ROOT,check=True)
 print('PASS published asset hashes, source identity and fresh Oracle fixture contracts')
if __name__=='__main__':
 if len(sys.argv)!=2 or sys.argv[1] not in ('unit','integration'):raise SystemExit('unit|integration required')
 globals()[sys.argv[1]]()
