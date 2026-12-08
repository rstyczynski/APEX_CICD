"""Compare a native package's full dist file inventory and bytes to one Git tag."""
import argparse,hashlib,json,subprocess,zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('repository',type=Path);p.add_argument('tag');p.add_argument('archive',type=Path);p.add_argument('receipt',type=Path);a=p.parse_args()
def git(*args):return subprocess.check_output(['git','-C',str(a.repository),*args])
source=git('rev-parse',a.tag+'^{commit}').decode().strip()
expected={x.removeprefix('dist/') for x in git('ls-tree','-r','--name-only',source,'--','dist').decode().splitlines()}
with zipfile.ZipFile(a.archive) as z:
 actual={i.filename for i in z.infolist() if not i.is_dir()}
 assert actual==expected,{'extra':sorted(actual-expected),'missing':sorted(expected-actual)}
 for name in sorted(actual):
  assert not Path(name).is_absolute() and '..' not in Path(name).parts
  assert z.read(name)==git('show',source+':dist/'+name),name
out={'tag':a.tag,'source':source,'archive':a.archive.name,'sha256':hashlib.sha256(a.archive.read_bytes()).hexdigest(),'native_dist_files':len(expected),'all_inventory_and_bytes_match_tag':True}
a.receipt.write_text(json.dumps(out,indent=2)+'\n');print('PASS',a.tag,a.archive.name,len(expected),'native dist files match immutable Git state')
