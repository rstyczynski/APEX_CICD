"""Overlay only reviewed E.30 delivery and its existing master-index entry in a clean Pages clone."""
from argparse import ArgumentParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import re,html,shutil,json
r=Path(__file__).resolve().parent
root=r.parents[1]
parser=ArgumentParser(description=__doc__)
parser.add_argument('--pages-dir', type=Path, default=root/'.local-apex/e30/pages-final')
pages=parser.parse_args().pages_dir.resolve()
if not (pages/'training/foundation/index.html').is_file():
 raise SystemExit('Select a Pages checkout containing the Foundation index.')
canonical={'E.27':'selective-sql-transfers','E.27.1':'selective-sql-transfers','E.28':'receiving-pull-requests','E.29':'apex-page-transfer-and-migration'}
def rewrite(s,source):
 def link(m):
  raw=html.unescape(m[2]);u=urlsplit(raw)
  if u.scheme or u.netloc or not u.path:return m[0]
  target=(source.parent/unquote(u.path)).resolve()
  if target==root/'docs/training/index.html':dest='/APEX_CICD/training/foundation/'
  elif any(target==root/f'progress/{key}/sprint_{key}_user_manual.html' for key in canonical):
   key=next(key for key in canonical if target==root/f'progress/{key}/sprint_{key}_user_manual.html');dest='/APEX_CICD/training/foundation/'+canonical[key]+'/'
  elif target.is_relative_to(r) and not target.is_relative_to(r/'chat'):return m[0]
  else:
   assert target.is_relative_to(root),str(target)
   dest='https://github.com/rstyczynski/APEX_CICD/blob/main/'+str(target.relative_to(root))
  if u.query:dest+='?'+u.query
  if u.fragment:dest+='#'+u.fragment
  return m[1]+'="'+html.escape(dest,quote=True)+'"'
 return re.sub(r'(href|src)="([^"]+)"',link,s)
for relative in ['training/e30','training/foundation/branch-and-release-workflow']:
 dest=pages/relative;dest.mkdir(parents=True,exist_ok=True)
 for p in r.iterdir():
  if p.is_file() and not p.name.startswith('~$') and p.suffix in ['.md','.html','.css','.png','.jpg','.jpeg','.pptx']:
   (dest/p.name).write_text(rewrite(p.read_text(),p)) if p.suffix=='.html' else shutil.copy2(p,dest/p.name)
 shutil.copytree(r/'tests',dest/'tests',dirs_exist_ok=True)
 shutil.copytree(r/'vscode-steps',dest/'vscode-steps',dirs_exist_ok=True)
 (dest/'screenshots').mkdir(exist_ok=True)
 for item in json.loads((r/'screenshots/captures.json').read_text()):shutil.copy2(r/'screenshots'/item['file'],dest/'screenshots'/item['file'])
 for item in json.loads((r/'screenshots/captures.json').read_text()):
  for raw in re.findall(r'raw/[\w.\-]+?\.(?:png|jpg|jpeg)',item.get('framing','')):
   (dest/'screenshots/raw').mkdir(exist_ok=True);shutil.copy2(r/'screenshots'/raw,dest/'screenshots'/raw)
 (dest/'screenshots/index.html').write_text(rewrite((r/'screenshots/index.html').read_text(),r/'screenshots/index.html'))
 (dest/'index.html').write_text(rewrite((r/'sprint_E.30_user_manual.html').read_text(),r/'sprint_E.30_user_manual.html'))
p=pages/'training/foundation/index.html'
s=p.read_text().replace('<strong>Preparation guide.</strong> Rehearse partner transfers','<strong>Execution and handover edition.</strong> Follow verified partner transfers').replace('Branch and release preparation guide','Partner branches and releases')
s=s.replace('Each walkthrough has CLI and VS Code modes.', 'The first three walkthroughs offer both CLI and VS Code. E.30 uses the terminal.')
s=re.sub(r'^[ \t]*<a href="(?:[^"]*/)?branch-and-release-workflow/\?mode=vscode"[^>]*>[^<]*</a>\n', '', s, flags=re.M)
s=s.replace('branch-and-release-workflow/?mode=cli"', 'branch-and-release-workflow/"')
p.write_text(s)
print('Prepared both existing E.30 aliases and updated only its master index entry')

shutil.copy2(root/'docs/training/redirect.html',pages/'training/index.html')
