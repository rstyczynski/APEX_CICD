"""Re-render saved structured snapshots as readable tool activity; add no history."""
import html,json,os,re
from pathlib import Path
from archive_chat import ROOT,pretty,page,redact
meta={}
for f in (Path.home()/'.codex/sessions').rglob('*'+os.environ['CODEX_THREAD_ID']+'*.jsonl'):
 for line in f.read_text().splitlines():
  try:r=json.loads(line)
  except ValueError:continue
  p=r.get('payload',{})
  if r.get('type')=='response_item' and p.get('type') in ('function_call','custom_tool_call'):
   meta[p.get('call_id')]=((p.get('namespace','')+'.' if p.get('namespace') else '')+p.get('name','Tool'),p['type'])
idx={r['base']:r for r in json.loads((ROOT/'snapshots.json').read_text())}
count=0
for source in ROOT.glob('*.jsonl'):
 base=source.stem;rows=[json.loads(line) for line in source.read_text().splitlines()]
 coverage=idx[base]['coverage'];md=['# E.20 tool activity','',coverage,'',f'[Conversation]({base}.md) · [HTML]({base}-tools.html)','']
 body=f'<nav><a href="{base}.html">Conversation</a> · <a href="index.html">Index</a></nav><h1>Tool activity</h1>'
 for r in rows:
  n=r['record'];kind=r['type'];stamp=r.get('timestamp','timestamp unavailable')
  if kind=='message':
   body+=f'<p id="r{n}"><a href="{base}.html#r{n}">{html.escape(r["role"].capitalize())} message · source record {n}</a></p>';continue
  name,native_kind=meta.get(r.get('call_id'),(r.get('name','Tool'),''));r['name']=name
  value=r['content']
  if isinstance(value,str):value=redact(value)
  r['content']=value
  rendered=value if kind=='call' and native_kind=='custom_tool_call' and isinstance(value,str) else pretty(value)
  title=f'{name} {kind} · {stamp} · source record {n}'
  fence='`'*max(3,max([len(m.group())+1 for m in re.finditer(r'`{3,}',rendered)]+[3]))
  md.extend(['## '+title,'',fence+'text',rendered,fence,''])
  body+=f'<details id="r{n}"><summary>{html.escape(title)}</summary><pre>{html.escape(rendered)}</pre></details>'
 (ROOT/(base+'-tools.md')).write_text('\n'.join(md));(ROOT/(base+'-tools.html')).write_text(page('E.20 tool activity',body))
 source.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows));count+=1
print(f'Re-rendered {count} saved tool views from existing source only; namespaces from native call IDs; structured multi-result envelopes unwrapped; no turns added')
