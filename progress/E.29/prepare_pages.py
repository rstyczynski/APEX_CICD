"""Prepare only the labeled execution draft and actual reviewed images in a Pages clone."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
import html,re,shutil,json
root=Path(__file__).resolve().parents[2];sprint=root/'progress/E.29';pages=root/'.local-apex/e29/pages/repo_interchange_e29';pages.mkdir(parents=True,exist_ok=True)
def rewrite(text,source,is_gallery=False):
 def link(m):
  raw=html.unescape(m[1]);u=urlsplit(raw)
  if u.scheme or u.netloc or not u.path:return m[0]
  target=(source.parent/unquote(u.path)).resolve()
  if target==sprint/'sprint_E.29_user_manual.html':url=('../' if is_gallery else './')
  elif target.is_relative_to(sprint/'screenshots'):
   url=('' if is_gallery else 'screenshots/')+str(target.relative_to(sprint/'screenshots'))
  else:
   if not target.is_relative_to(root):raise ValueError('external local link')
   relative=target.relative_to(root)
   if relative.suffix=='.html' and relative.with_suffix('.md').exists():relative=relative.with_suffix('.md')
   url='https://github.com/rstyczynski/APEX_CICD/blob/e29-execution-evidence/'+str(relative)
  if u.query:url+='?'+u.query
  if u.fragment:url+='#'+u.fragment
  return 'href="'+html.escape(url,quote=True)+'"'
 return re.sub(r'href="([^"]+)"',link,text)
manual=sprint/'sprint_E.29_user_manual.html';(pages/'index.html').write_text(rewrite(manual.read_text(),manual))
images=pages/'screenshots';images.mkdir(exist_ok=True)
captures=json.loads((sprint/'screenshots/captures.json').read_text())
for capture in captures:
 path=sprint/'screenshots'/capture['file'];shutil.copy2(path,images/path.name)
gallery=sprint/'screenshots/index.html'
rendered=rewrite(gallery.read_text(),gallery,True)
# Dynamic evidence links need the same public destination as ordinary anchors.
for capture in captures:
 for record in capture['evidence']:
  rewritten=rewrite('href="'+html.escape(record['href'],quote=True)+'"',gallery,True)
  record['href']=html.unescape(re.fullmatch(r'href="(.*)"',rewritten)[1])
serialized=json.dumps(captures,ensure_ascii=False).replace('<','\\u003c')
rendered=re.sub(r'const captures = .*?;(?=\nconst viewer)' ,lambda m:'const captures = '+serialized+';',rendered,count=1)
(images/'index.html').write_text(rendered)
print('Prepared execution draft:',pages.relative_to(root))
