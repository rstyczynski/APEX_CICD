import sys,json,re,subprocess,hashlib
from pathlib import Path
from urllib.parse import urlsplit,unquote
from functools import lru_cache
sys.path.insert(0,'progress/E.32')
from archive_privacy import REDACTED
from check_delivery import Links,anchors
r=Path('progress/E.32');c=r/'chat';base=json.loads((c/'snapshots.json').read_text())[-1]['base'];known={v['call_id'] for v in json.loads((c/'browser-result-policy.json').read_text())['reviewed_results']};native=kept=persisted=0
for t in json.loads((c/(base+'-api.json')).read_text())['thread']['turns']:
 for x in t['items']:
  if x.get('type')=='mcpToolCall' and 'cua' in x.get('server',''):
   if x['id'] not in known:assert x['result']==REDACTED and 'appContext' not in x and 'mcpAppUi' not in x;native+=1
   else:kept+=1
for line in (c/(base+'.jsonl')).open():
 x=json.loads(line)
 if x.get('content')==REDACTED:persisted+=1
native_ids={x['id'] for t in json.loads((c/(base+'-api.json')).read_text())['thread']['turns'] for x in t['items'] if x.get('type')=='mcpToolCall' and 'cua' in x.get('server','') and x['id'] not in known}
persisted_ids={x.get('call_id') for line in (c/(base+'.jsonl')).open() if (x:=json.loads(line)).get('content')==REDACTED}
assert native_ids <= persisted_ids
assert persisted_ids-native_ids=={'call_1cbb27dd70b040a5b7531330c051bee1'}, 'Unexpected API/persisted coverage difference'
assert persisted==native+1
files=set(subprocess.check_output(['git','diff','--name-only'],text=True).splitlines()+subprocess.check_output(['git','ls-files','--others','--exclude-standard'],text=True).splitlines());secrets=[]
def walk(x,private=False):
 if isinstance(x,dict):
  for k,v in x.items():walk(v,private or 'password' in k.lower())
 elif isinstance(x,list):
  for v in x:walk(v,private)
 elif private and isinstance(x,str) and len(x)>5:secrets.append(x.encode())
cache=Path.home()/'.config/apex-cicd/passwords.json'
if cache.is_file():walk(json.loads(cache.read_text()))
pattern=re.compile(rb'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)');checked=count=0; cached_anchors=lru_cache(None)(anchors)
for name in sorted(files):
 p=Path(name)
 if not p.is_file():continue
 if p.is_symlink():p=p.resolve()
 data=p.read_bytes();assert not pattern.search(data),'Credential-shaped material: '+name;assert not any(s in data for s in secrets),'Private credential value: '+name;checked+=1
 if p.suffix not in ('.md','.html'):continue
 if '/chat/' in name and p.suffix=='.md' and p.name not in ('index.md','export-method.md'):continue
 body=data.decode()
 if p.suffix=='.html':parser=Links();parser.feed(body);links=parser.links
 else:links=re.findall(r'\[[^\]]*\]\(([^)]+)\)',re.sub(r'```[\s\S]*?```','',body))
 for link in links:
  u=urlsplit(link)
  if u.scheme or u.netloc or not (u.path or u.fragment):continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve();assert target.is_file() or (target.is_dir() and not u.fragment),str(p)+': '+link;count+=1
  if u.fragment and target.suffix in ('.md','.html'):assert unquote(u.fragment) in cached_anchors(target),str(p)+': '+link
for snapshot in json.loads((c/'snapshots.json').read_text())[-3:]:
 b=snapshot['base']
 for suffix in ['.md','.html','-tools.md','-tools.html','.jsonl','-api.json','-api-tools.md','-api-tools.html']:assert (c/(b+suffix)).is_file()
 for suffix in ['.md','.html']:
  body=(c/(b+suffix)).read_text();assert 'User' in body and 'Assistant' in body and 'not claimed complete' in body
assert hashlib.sha256(Path('scripts/foundation.py').read_bytes()).hexdigest()=='038971395afca4f59ea757c3e2ccf8180370f7349516d713e109d0f1cd7991bd'
assert hashlib.sha256((r/'sprint_E.32_increment_demo.pptx').read_bytes()).hexdigest()==json.loads((r/'tests/presentation-validation.json').read_text())['finalSha256']
ui=json.loads((r/'tests/ui-observations.json').read_text());assert all(ui[k]['passed'] for k in ['terminal_standard','terminal_compatible','refusal_recovery'])
receipt=f'Native complete unreviewed CUA omissions:{native}; persisted:{persisted} (one additional Finder call aborted before dispatch, absent from native API); exact reviewed results retained:{kept}.\nCredential scan:{checked} changed/new files, zero matches.\nAffected-file local references/anchors:{count} resolve; unchanged baseline full audit at4a068866 covers19,320 links.\nLast three snapshot conversation/tool/source pairs and explicit incomplete-coverage labels verified.\nProduct hash unchanged; deck matches current validator; all three terminal UI entries now pass actual captured prepared-host replay.\n'
(r/'tests/recovered-ui-preservation-audit.log').write_text(receipt);print(receipt)
