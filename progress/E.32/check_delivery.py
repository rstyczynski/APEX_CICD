"""Static delivery gate plus explicitly separate genuine UI acceptance receipts."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,re,sys
ROOT=Path(__file__).resolve().parents[2];SPRINT=ROOT/'progress/E.32'
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  for k in ('href','src'):
   if k in a:self.links.append(a[k])

def anchors(file):
 text=file.read_text()
 if file.suffix=='.html':
  p=Links();p.feed(text);return p.ids
 text=re.sub(r'```[\s\S]*?```','',text)
 found=set();counts={}
 for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*$',text,re.M):
  explicit=re.search(r'\{#([^}]+)\}',heading)
  if explicit:found.add(explicit[1]);heading=heading[:explicit.start()]
  slug=re.sub(r'[^\w\s-]','',heading.strip().lower()).replace(' ','-')
  number=counts.get(slug,0);counts[slug]=number+1
  found.add(slug+('-'+str(number) if number else ''))
 found.update(re.findall(r'<(?:a|span)[^>]+(?:id|name)=["\']([^"\']+)',text))
 return found

def check_links(scope=SPRINT):
 errors=[];count=0
 for file in scope.rglob('*'):
  if file.suffix not in ('.md','.html') or file.name.endswith('-prompt.md'):continue
  # Only verbatim historical Markdown conversation/tool text is excluded. Its generated HTML
  # has escaped source text, so all actual navigation/assets/anchors remain fully checkable.
  if 'chat' in file.relative_to(scope).parts and file.suffix=='.md' and file.name not in ('index.md','export-method.md'):continue
  text=file.read_text()
  if file.suffix=='.html':p=Links();p.feed(text);links=p.links
  else:
   text=re.sub(r'```[\s\S]*?```','',text);links=re.findall(r'\[[^\]]*\]\(([^)]+)\)',text)
  for link in links:
   u=urlsplit(link)
   if u.scheme or u.netloc:continue
   if not u.path and not u.fragment:continue
   target=(file.parent/unquote(u.path)).resolve() if u.path else file.resolve();count+=1
   if not target.is_file():errors.append(str(file)+': '+link);continue
   if u.fragment and target.suffix in ('.md','.html') and unquote(u.fragment) not in anchors(target):errors.append(str(file)+': missing anchor '+link)
 if errors:raise AssertionError('Unresolved delivery links/anchors:\n'+'\n'.join(errors))
 return count

def main():
 count=check_links()
 if '--links-only' in sys.argv:
  print('LOCAL_LINKS_PASS',count);return
 required=['sprint_E.32_user_manual.md','sprint_E.32_increment_demo.md','sprint_E.32_increment_demo.pptx','sprint_E.32_handover.md','screenshots/index.html','chat/index.md','chat/index.html']
 for name in required:assert (SPRINT/name).is_file(),'Pending required delivery artifact: '+name
 for filename in ['screenshots/index.html','chat/index.html']:
  p=Links();p.feed((SPRINT/filename).read_text());assert p.links,'Missing local navigation: '+filename
 # This receipt records actual browser/terminal/print observations. Its existence alone is not proof;
 # phase review must inspect its direct tool references and captures too.
 ui=SPRINT/'tests/ui-observations.json'
 assert ui.is_file(),'Actual browser/print/VS Code/gallery/archive visual observations pending; see screenshots/capture-gap.md'
 observations=json.loads(ui.read_text())
 for key in ['terminal_standard','terminal_compatible','refusal_recovery','html','print','gallery_navigation','archive_navigation']:
  assert observations.get(key,{}).get('passed') is True,'Unverified required UI behavior: '+key
 print('DELIVERY_PASS',count,'resolved local links; direct UI receipts require independent review')
if __name__=='__main__':main()
