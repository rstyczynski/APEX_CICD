"""Read accessible native session history; preserve actual turns without reconstruction."""
import collections,datetime,html,json,os,re
from pathlib import Path
PRIVATE_LABELS=tuple(json.loads(os.environ['APEX_ARCHIVE_PRIVATE_LABELS']))
if not PRIVATE_LABELS or not all(isinstance(x,str) and x for x in PRIVATE_LABELS):
 raise ValueError('APEX_ARCHIVE_PRIVATE_LABELS must be a nonempty JSON array of nonempty strings')
PRIVATE_LINE_PATTERN=re.compile(r'(?im)^.*(?:'+'|'.join(map(re.escape,PRIVATE_LABELS))+r').*$')

ROOT=Path(__file__).parent/'chat'
THREAD=os.environ['CODEX_THREAD_ID']
STAMP=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
BASE=f'{STAMP}_{THREAD}'
CONTEXT=os.environ.get('E20_ARCHIVE_CONTEXT','initial E.20 execution; no automatic retry observed')

def text(v):
 if isinstance(v,str):return v
 if isinstance(v,list):return '\n\n'.join(filter(None,map(text,v)))
 if isinstance(v,dict):
  if v.get('type') in ('input_text','output_text','text'):return v.get('text','')
  if v.get('type') in ('image','input_image','image_url'):return '[Image attachment; accessible reference retained in structured source.]'
 return ''

def pretty(v):
 if isinstance(v,str):
  try:return pretty(json.loads(v))
  except (ValueError,RecursionError):return v
 if isinstance(v,list):return '\n\n'.join(map(pretty,v))
 if isinstance(v,dict):
  if v.get('type') in ('image','image_url','input_image'):return '[Returned image; reference retained in structured source.]'
  return '\n\n'.join(k.replace('_',' ').capitalize()+': '+pretty(x) for k,x in v.items())
 return str(v)

def redact(s):
 for private_label in PRIVATE_LABELS:
  s=re.sub(re.escape(private_label),"[REDACTED unrelated private metadata]",s,flags=re.I)
 return re.sub(r'(?i)gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}', '[REDACTED credential]',s)

def page(title,body):
 return '<!doctype html><meta charset="utf-8"><title>'+html.escape(title)+'</title><style>body{max-width:1100px;margin:2em auto;padding:0 1em;font:17px/1.6 system-ui;color:#17233a;background:#fafbfe}article{border-top:2px solid #d5deef;margin-top:2em}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#eef2f8;padding:1em}nav{position:sticky;top:0;background:#fff;padding:.7em}h2{color:#164d8f}</style>'+body

def main():
 ROOT.mkdir(exist_ok=True)
 files=sorted((Path.home()/'.codex/sessions').rglob('*'+THREAD+'*.jsonl'))
 records=[];bad=0
 for f in files:
  for line in f.read_text().splitlines():
   try:records.append(json.loads(line))
   except ValueError:bad+=1
 # Retain message/tool source only: internal instructions/reasoning/accounting/state are excluded.
 retained=[];turns=[];tools=[];calls={};seen=set()
 canonical={(p.get('role'),text(p.get('content',[])).strip()) for r in records if r.get('type')=='response_item' and (p:=r.get('payload',{})).get('type')=='message'}
 for n,r in enumerate(records,1):
  p=r.get('payload',{});kind=p.get('type');stamp=r.get('timestamp','timestamp unavailable');role=None;body=''
  if r.get('type')=='response_item' and kind=='message' and p.get('role') in ('user','assistant'):
   role=p['role'];body=text(p.get('content',[]))
   if role=='user' and ('<environment_context>' in body and '# AGENTS.md instructions' in body):
    # This is an actual user-supplied project-instructions turn; preserve it.
    pass
  elif r.get('type')=='event_msg' and kind=='item_completed':
   item=p.get('item',{});role={'UserMessage':'user','AgentMessage':'assistant'}.get(item.get('type'))
   body=text(item.get('content',[])) or item.get('text','')
   if (role,body.strip()) in canonical:role=None
  if role and body:
   retained.append({'record':n,'timestamp':stamp,'type':'message','role':role,'phase':p.get('phase',''),'text':redact(body)})
   turns.append((n,stamp,role.capitalize(),p.get('phase',''),redact(body)));continue
  if r.get('type')=='response_item' and kind in ('function_call','custom_tool_call','function_call_output','custom_tool_call_output'):
   if kind in ('function_call','custom_tool_call'):
    name=(p.get('namespace','')+'.' if p.get('namespace') else '')+p.get('name','Tool');calls[p.get('call_id')]=name;label='call';value=p.get('arguments',p.get('input',''))
   else:name=calls.get(p.get('call_id'),'Tool');label='result';value=p.get('output','')
   item={'record':n,'timestamp':stamp,'type':label,'name':name,'call_id':p.get('call_id'),'content':value}
   if label=='result' and any(v in str(item['content']) for v in PRIVATE_LABELS+('PID COMMAND','KeePassXC','ID: DocStage','outline sidebar')):item['content']='[REDACTED unrelated private browser/process context; no sprint evidence removed from the separate product execution records]'
   if label=='result' and 'cua_repl' in name:
    try:
     value=json.loads(item['content']) if isinstance(item['content'],str) else item['content']
     def scrub(v):
      if isinstance(v,dict):
       if v.get('type') in ('image','image_url','input_image'):return {'type':'text','text':'[REDACTED native window image containing unrelated tabs; isolated product viewport evidence is retained separately]'}
       return {k:scrub(x) for k,x in v.items()}
      if isinstance(v,list):return [scrub(x) for x in v]
      return v
     item['content']=scrub(value)
    except (ValueError,TypeError):pass
   if label=='result' and isinstance(item['content'],str):
    item['content']=PRIVATE_LINE_PATTERN.sub('[REDACTED unrelated personal browser content observed during app selection]',item['content'])
   def private_scrub(v):
    if isinstance(v,str):return PRIVATE_LINE_PATTERN.sub('[REDACTED unrelated personal browser content observed during app selection]',v) if label=='result' else v
    if isinstance(v,dict):return {k:private_scrub(x) for k,x in v.items()}
    if isinstance(v,list):return [private_scrub(x) for x in v]
    return v
   item=private_scrub(item)
   item=json.loads(redact(json.dumps(item,ensure_ascii=False)));retained.append(item)
   tools.append((n,stamp,name,label,pretty(item['content'])))
 source=ROOT/(BASE+'.jsonl');source.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in retained))
 coverage=f'Thread {THREAD}; exported {STAMP}; {CONTEXT}. Native local session-history JSONL fallback, {len(files)} matching files, accessible source records 1–{len(records)}; {len(turns)} user/assistant messages and {len(tools)} tool records. {bad} partial/unreadable records skipped. Writer buffers, unavailable history and later messages are excluded. Internal instructions, reasoning and duplicate state/accounting records are excluded. Credential-shaped tokens are explicitly redacted. This archive is not claimed complete.'
 nav=f'<nav><a href="index.html">Snapshot index</a> · <a href="{BASE}-tools.html">Tool activity</a> · <a href="{BASE}.md">Markdown</a> · <a href="{BASE}.jsonl">Structured source</a></nav>'
 md=['# E.20 conversation','',coverage,'',f'[Index](index.md) · [HTML]({BASE}.html) · [Tool activity]({BASE}-tools.md)',''];body=nav+'<h1>E.20 conversation</h1><p>'+html.escape(coverage)+'</p>'
 for n,stamp,role,phase,value in turns:
  label=f'{role} · {stamp}'+(' · '+phase if phase else '')
  md.extend(['## '+label,'',value,'',f'[Associated tool timeline, source record {n}]({BASE}-tools.md)',''])
  body+=f'<article id="r{n}"><h2>{html.escape(label)}</h2><div style="white-space:pre-wrap">{html.escape(value)}</div><a href="{BASE}-tools.html#r{n}">Tool timeline near source record {n}</a></article>'
 # Tool anchors for every conversation record keep association links valid.
 toolmd=['# E.20 tool activity','',coverage,'',f'[Conversation]({BASE}.md) · [HTML]({BASE}-tools.html)',''];toolhtml=f'<nav><a href="{BASE}.html">Conversation</a> · <a href="index.html">Index</a></nav><h1>Tool activity</h1>'
 for entry in sorted([(n,'message',stamp,role,value) for n,stamp,role,phase,value in turns]+[(n,label,stamp,name,value) for n,stamp,name,label,value in tools]):
  n,label,stamp,name,value=entry
  if label=='message':toolhtml+=f'<p id="r{n}"><a href="{BASE}.html#r{n}">{html.escape(name)} message · source record {n}</a></p>';continue
  title=f'{name} {label} · {stamp} · source record {n}'
  fence='`'*max(3,max([len(m.group())+1 for m in re.finditer(r'`{3,}',value)]+[3]))
  toolmd.extend(['## '+title,'',fence+'text',value,fence,''])
  toolhtml+=f'<details id="r{n}"><summary>{html.escape(title)}</summary><pre>{html.escape(value)}</pre></details>'
 (ROOT/(BASE+'.md')).write_text('\n'.join(md));(ROOT/(BASE+'.html')).write_text(page('E.20 conversation',body))
 (ROOT/(BASE+'-tools.md')).write_text('\n'.join(toolmd));(ROOT/(BASE+'-tools.html')).write_text(page('E.20 tool activity',toolhtml))
 manifest=ROOT/'snapshots.json';snapshots=json.loads(manifest.read_text()) if manifest.exists() else []
 snapshots.append({'base':BASE,'thread':THREAD,'exported':STAMP,'context':CONTEXT,'coverage':coverage});manifest.write_text(json.dumps(snapshots,indent=2)+'\n')
 idx=['# E.20 chat archive','', 'Accessible native history snapshots; coverage and limitations are stated for every snapshot. No reconstruction or completeness claim.',''];ih='<h1>E.20 chat archive</h1>'
 for s in snapshots:
  b=s['base'];idx.extend([f'## {b}','',s['coverage'],'',f'[Conversation Markdown]({b}.md) · [HTML]({b}.html) · [Tools Markdown]({b}-tools.md) · [Tools HTML]({b}-tools.html) · [Structured source]({b}.jsonl)',''])
  ih+='<article><h2>'+html.escape(b)+'</h2><p>'+html.escape(s['coverage'])+'</p>'+ ' · '.join(f'<a href="{b}{suffix}">{label}</a>' for suffix,label in [('.md','Markdown'),('.html','HTML'),('-tools.md','Tools Markdown'),('-tools.html','Tools HTML'),('.jsonl','Structured source')])+'</article>'
 (ROOT/'index.md').write_text('\n'.join(idx));(ROOT/'index.html').write_text(page('E.20 chat archive',ih))
 print(coverage)
if __name__=='__main__':main()
