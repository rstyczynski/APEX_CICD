"""Read accessible native session history; preserve actual turns without reconstruction."""
import base64,collections,datetime,hashlib,html,io,json,os,re
from PIL import Image
from pathlib import Path
from urllib.parse import urlsplit,unquote
# Carry forward explicit private-label redactions from this same native thread.
# Retried invocations must not silently lose earlier privacy exclusions.
private_labels=set(json.loads(os.environ['APEX_ARCHIVE_PRIVATE_LABELS']))
for history_path in (Path.home()/'.codex/sessions').rglob('*'+os.environ['CODEX_THREAD_ID']+'*.jsonl'):
 for history_line in history_path.open():
  try: history_call=json.loads(history_line).get('payload',{})
  except ValueError: continue
  if history_call.get('type')!='custom_tool_call' or history_call.get('name')!='exec': continue
  for command_match in re.finditer(r'(?:"cmd"|cmd)\s*:\s*("(?:\\.|[^"\\])*")',history_call.get('input','')):
   try: previous_command=json.loads(command_match[1])
   except ValueError: continue
   match=re.match(r"APEX_ARCHIVE_PRIVATE_LABELS='(\[[^']*\])'",previous_command)
   if match:
    try: private_labels.update(json.loads(match[1]))
    except ValueError: pass
PRIVATE_LABELS=tuple(private_labels)
if not PRIVATE_LABELS or not all(isinstance(x,str) and x for x in PRIVATE_LABELS):
 raise ValueError('APEX_ARCHIVE_PRIVATE_LABELS must be a nonempty JSON array of nonempty strings')
PRIVATE_LINE_PATTERN=re.compile(r'(?im)^.*(?:youtube\.com|YouTube|'+'|'.join(map(re.escape,PRIVATE_LABELS))+r').*$')

ROOT=Path(__file__).parent/'chat'
THREAD=os.environ['CODEX_THREAD_ID']
STAMP=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
BASE=f'{STAMP}_{THREAD}'
CONTEXT=os.environ.get('E32_ARCHIVE_CONTEXT','initial E.32 execution; no automatic retry observed')

MEDIA=ROOT/(BASE+'-assets')
media_policy=json.loads((ROOT/'media-policy.json').read_text()) if (ROOT/'media-policy.json').exists() else {'images':[]}
media_hashes={v['sha256'] for v in media_policy['images']}
media_pixels={v['pixelIdentity'] for v in media_policy['images']}
media_omissions=0
def preserve_image(value):
 global media_omissions
 url=value.get('image_url',value.get('url',''))
 if isinstance(url,dict):url=url.get('url','')
 if not url and value.get('data'):url='data:'+value.get('mimeType','image/png')+';base64,'+value['data']
 try:
  if not isinstance(url,str) or not url.startswith('data:'):raise ValueError('image bytes not accessible')
  data=base64.b64decode(url.split(',',1)[1]);digest=hashlib.sha256(data).hexdigest();im=Image.open(io.BytesIO(data));rgb=im.convert('RGB');identity=str(rgb.size)+hashlib.sha256(rgb.tobytes()).hexdigest()
  if digest not in media_hashes and identity not in media_pixels:raise ValueError('unreviewed native UI media')
  extension={'PNG':'png','JPEG':'jpg','WEBP':'webp'}.get(im.format)
  if not extension:raise ValueError('unsupported image container')
  MEDIA.mkdir(exist_ok=True);name=digest+'.'+extension;asset=MEDIA/name
  if not asset.exists():asset.write_bytes(data)
  return {'type':'text','text':'[Returned sprint image]('+MEDIA.name+'/'+name+')'}
 except Exception as error:
  media_omissions+=1
  return {'type':'text','text':'[Image omitted: '+str(error)+'; no claim of complete media coverage.]'}

def text(v):
 if isinstance(v,str):return v
 if isinstance(v,list):return '\n\n'.join(filter(None,map(text,v)))
 if isinstance(v,dict):
  if v.get('type') in ('input_text','output_text','text'):return v.get('text','')
  if v.get('type') in ('image','input_image','image_url'):return '[Image attachment; accessible reference retained in structured source.]'
 return ''


def is_environment_state(body):
 return bool(re.fullmatch(r'\s*<environment_context>[\s\S]*</environment_context>\s*',body))

def pretty(v):
 if isinstance(v,str):
  try:return pretty(json.loads(v))
  except (ValueError,RecursionError):
   # Native stdout can mix ordinary progress lines and complete JSON objects.
   # Render those machine-result blocks as labels too; command/code strings
   # remain verbatim in their explicitly handled parent fields below.
   lines=v.splitlines();out=[];i=0
   while i<len(lines):
    if lines[i].lstrip().startswith(('{','[')):
     remaining='\n'.join(lines[i:]);trimmed=remaining.lstrip();leading=len(remaining)-len(trimmed)
     try:
      decoded,end=json.JSONDecoder().raw_decode(trimmed)
      if isinstance(decoded,(dict,list)):
       out.append(pretty(decoded));consumed=leading+end;tail=remaining[consumed:]
       if tail.strip():out.append(pretty(tail.lstrip('\n')))
       return '\n'.join(out)
     except (ValueError,RecursionError):pass
    out.append(lines[i]);i+=1
   return '\n'.join(out) if lines else v
 if isinstance(v,list):return '\n\n'.join(map(pretty,v))
 if isinstance(v,dict):
  if v.get('type') in ('image','image_url','input_image'):return pretty(preserve_image(v))
  return '\n\n'.join(k.replace('_',' ').capitalize()+': '+(x if k in ('code','cmd','command','input') and isinstance(x,str) else pretty(x)) for k,x in v.items())
 return str(v)

def redact(s):
 s=re.sub(r'(?i)((?:session|cs|dialogCs)%3D)[^%&\s<>]+',r'\1[REDACTED encoded APEX token]',s)
 # Suppress unrelated home-folder picker metadata surfaced by the native dialog.
 # Keep the requested synthetic training paths and all actual Git/APEX evidence.
 s=re.sub(r'(?im)^.*(?:text field .*URL: file:///Users/[^/\s]+/[^\r\n]*|Value: OneDrive[^\r\n]*).*$','[REDACTED unrelated native home-folder picker metadata]',s)
 s=re.sub(r'(?i)Connection with [^!\r\n]+ has been lost!','[REDACTED unrelated device notification]',s)
 s=re.sub(r'(?im)(ORACLE PASSWORD FOR SYS, SYSTEM AND PDBADMIN:)\s*[^\r\n]+',r'\1 [REDACTED transient service credential]',s)
 s=re.sub(r"https?://login\.microsoftonline\.com/[^\s<>\"\']+", "[REDACTED unrelated authentication URL]",s)
 s=re.sub(r'(?i)([?&](?:cs|dialogCs)=)[A-Za-z0-9_%+/.=-]+',r'\1[REDACTED APEX checksum token]',s)
 s=re.sub(r'Aa1_[a-fA-F0-9]{24,64}', '[REDACTED transient generated secret]', s)
 s=re.sub(r'QWExX[A-Za-z0-9+/]{32,}={0,2}', '[REDACTED encoded transient generated secret]', s)
 s=re.sub(r'(?i)(session=)[0-9]+',r'\1[REDACTED APEX session token]',s)
 s=re.sub(r'(f\?p=[0-9]+:[^: <>]*:)[0-9]+',r'\1[REDACTED APEX session token]',s)
 # Unrelated document titles/customer/personal folder labels surfaced in Office
 # open dialogs are outside this sprint's evidence and explicitly redacted.
 for private_label in PRIVATE_LABELS:
  s=re.sub(re.escape(private_label),'[REDACTED unrelated private document/folder metadata]',s,flags=re.IGNORECASE)
 s=re.sub(r'([?&]sig=)[A-Za-z0-9%_+/.=-]+',r'\1[REDACTED signed artifact signature]',s)
 s=re.sub(r'(?i)[A-Z0-9._%+-]+@(?!example\.invalid)[A-Z0-9.-]+\.[A-Z]{2,}', '[REDACTED personal email]', s)
 return re.sub(r'(?i)gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}', '[REDACTED credential]',s)

def redact_tree(value):
 if isinstance(value,str):return redact(value)
 if isinstance(value,list):return [redact_tree(x) for x in value]
 if isinstance(value,dict):return {k:redact_tree(v) for k,v in value.items()}
 return value

def message_markdown(value):
 """Resolve existing workspace-relative links without changing message wording."""
 workspace=Path(__file__).resolve().parents[2]
 def replace(m):
  label,url=m.group(1),m.group(2);u=urlsplit(url)
  if u.scheme or u.netloc or not u.path or Path(u.path).is_absolute():return m.group(0)
  if (ROOT/unquote(u.path)).exists():return m.group(0)
  target=workspace/unquote(u.path)
  if not target.exists():return m.group(0)
  relative=os.path.relpath(target,ROOT)+(('#'+u.fragment) if u.fragment else '')
  return '['+label+']('+relative+')'
 pieces=re.split(r'(```.*?```)',value,flags=re.S)
 return ''.join(piece if piece.startswith('```') else re.sub(r'\[([^\]]*)\]\(([^)]+)\)',replace,piece) for piece in pieces)

def page(title,body):
 return '<!doctype html><meta charset="utf-8"><title>'+html.escape(title)+'</title><style>body{max-width:1100px;margin:2em auto;padding:0 1em;font:17px/1.6 system-ui;color:#17233a;background:#fafbfe}article{border-top:2px solid #d5deef;margin-top:2em}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#eef2f8;padding:1em}nav{position:sticky;top:0;background:#fff;padding:.7em}h2{color:#164d8f}</style>'+body

def native_api_snapshot():
 from read_history_api import read_history
 result=read_history();thread=result['thread'];counts=collections.Counter();api_texts=set()
 def clean(v):
  if isinstance(v,dict):
   if v.get('type') in ('reasoning','Reasoning'):return None
   if v.get('type') in ('image','image_url','input_image'):return preserve_image(v)
   return {k:clean(x) for k,x in v.items() if k not in ('memoryCitation',)}
  if isinstance(v,list):return [clean(x) for x in v if not (isinstance(x,dict) and x.get('type') in ('reasoning','Reasoning'))]
  if isinstance(v,str):
   if any(x in v for x in PRIVATE_LABELS+('code_challenge','Verify your identity','PID COMMAND','ELAPSED ARGS','KeePassXC','ID: DocStage','outline sidebar','.identity.oraclecloud.com/ui/v1/signin')):return '[REDACTED unrelated private browser/process context]'
   return redact(PRIVATE_LINE_PATTERN.sub( '[REDACTED unrelated personal browser tab]',v))
  return v
 kept=[]
 for turn in thread.get('turns',[]):
  items=[]
  for item in turn.get('items',[]):
   kind=item.get('type')
   if kind in ('reasoning','contextCompaction'):continue
   if kind=='userMessage' and is_environment_state(text(item.get('content',[]))):
    counts['excludedStateContext']+=1;continue
   if kind=='mcpToolCall' and 'cua' in str(item.get('server','')) and 'E31_PRIVATE_INITIAL_BROWSER_SELECTION' in str(item.get('arguments',{})):
    item=dict(item);item['result']={'redacted':'Initial existing-browser accessibility state omitted for privacy before opening the isolated task window; no task execution evidence omitted.'}
   counts[kind]+=1
   if kind=='agentMessage':api_texts.add(('assistant',item.get('text','').strip()))
   if kind=='userMessage':api_texts.add(('user',text(item.get('content',[])).strip()))
   items.append(clean(item))
  kept.append({k:clean(v) for k,v in turn.items() if k!='items'}|{'items':items})
 selected={k:thread.get(k) for k in ('id','createdAt','updatedAt','historyMode','cwd','status')}
 selected['turns']=kept
 return {'method':'Codex app-server thread/read, includeTurns=true, local stdio','redactions':'Internal reasoning excluded; unrelated personal browser/process context and native window images explicitly redacted; credential-shaped tokens redacted.','thread':selected},counts,api_texts

def main():
 ROOT.mkdir(exist_ok=True)
 api=None;api_counts={};api_texts=set();api_error=None
 try:api,api_counts,api_texts=native_api_snapshot()
 except Exception as e:api_error=str(e)
 files=sorted((Path.home()/'.codex/sessions').rglob('*'+THREAD+'*.jsonl'))
 records=[];bad=0
 for f in files:
  for line in f.read_text().splitlines():
   try:records.append(json.loads(line))
   except ValueError:bad+=1
 # Retain message/tool source only: internal instructions/reasoning/accounting/state are excluded.
 retained=[];turns=[];tools=[];calls={};seen=set();state_contexts=0;private_initial_calls=set()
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
  if role=='user' and is_environment_state(body):
   state_contexts+=1;continue
  if role and body:
   retained.append({'record':n,'timestamp':stamp,'type':'message','role':role,'phase':p.get('phase',''),'text':redact(body)})
   turns.append((n,stamp,role.capitalize(),p.get('phase',''),redact(body)));continue
  if r.get('type')=='response_item' and kind in ('function_call','custom_tool_call','function_call_output','custom_tool_call_output'):
   if kind in ('function_call','custom_tool_call'):
    name=(p.get('namespace','')+'.' if p.get('namespace') else '')+p.get('name','Tool');calls[p.get('call_id')]=name;label='call';value=p.get('arguments',p.get('input',''))
   else:name=calls.get(p.get('call_id'),'Tool');label='result';value=p.get('output','')
   if label=='call' and 'cua_repl' in name and 'E31_PRIVATE_INITIAL_BROWSER_SELECTION' in str(value):private_initial_calls.add(p.get('call_id'))
   item={'record':n,'timestamp':stamp,'type':label,'name':name,'call_id':p.get('call_id'),'content':value}
   if label=='result' and p.get('call_id') in private_initial_calls:item['content']='[REDACTED initial existing-browser accessibility state for privacy before opening the isolated task window; no task execution evidence omitted.]'
   if label=='result' and any(v in str(item['content']) for v in PRIVATE_LABELS+('code_challenge','Verify your identity','PID COMMAND','ELAPSED ARGS','KeePassXC','ID: DocStage','outline sidebar','.identity.oraclecloud.com/ui/v1/signin')):item['content']='[REDACTED unrelated private browser/process context; no sprint evidence removed from the separate product execution records]'
   if label=='result' and 'cua_repl' in name:
    try:
     value=json.loads(item['content']) if isinstance(item['content'],str) else item['content']
     def scrub(v):
      if isinstance(v,dict):
       if v.get('type') in ('image','image_url','input_image'):return preserve_image(v)
       return {k:scrub(x) for k,x in v.items()}
      if isinstance(v,list):return [scrub(x) for x in v]
      return v
     item['content']=scrub(value)
    except (ValueError,TypeError):pass
   if label=='result' and isinstance(item['content'],str):
    item['content']=PRIVATE_LINE_PATTERN.sub('[REDACTED unrelated personal browser content observed during app selection]',item['content'])
   def private_scrub(v):
    if isinstance(v,str):
     if label=='result':
      try:
       decoded=json.loads(v)
       if isinstance(decoded,(dict,list)):return private_scrub(decoded)
      except (ValueError,RecursionError):pass
      return PRIVATE_LINE_PATTERN.sub('[REDACTED unrelated personal browser content observed during app selection]',v)
     return v
    if isinstance(v,dict):
     if v.get('type') in ('image','image_url','input_image'):return preserve_image(v)
     return {k:private_scrub(x) for k,x in v.items()}
    if isinstance(v,list):return [private_scrub(x) for x in v]
    return v
   item=private_scrub(item)
   item=redact_tree(item);retained.append(item)
   body=item['content'] if label=='call' and kind=='custom_tool_call' and isinstance(item['content'],str) else pretty(item['content'])
   tools.append((n,stamp,name,label,body))
 if api is not None:(ROOT/(BASE+'-api.json')).write_text(json.dumps(api,ensure_ascii=False,indent=2)+'\n')
 if api is not None:
  native_texts={(role.lower(),value.strip()) for _,_,role,_,value in turns}
  # UI question cards may exist as actual native API assistant messages but only
  # as a tool invocation in persisted history. Preserve API text verbatim and
  # associate it with that exact call, without inventing a message timestamp.
  for turn in api['thread'].get('turns',[]):
   for item in turn.get('items',[]):
    if item.get('type')!='agentMessage':continue
    value=item.get('text','').strip()
    if ('assistant',value) in native_texts:continue
    title=value.splitlines()[0] if value else ''
    associations=[x for x in retained if x.get('type')=='call' and 'request_user_input' in x.get('name','') and title and title in str(x.get('content',''))]
    if len(associations)!=1:raise RuntimeError('Unmatched native API message; source retained, no chronology reconstructed')
    associated=associations[0];number=associated['record']+0.25
    stamp='Timestamp unavailable in native API UI card; associated tool call '+str(associated['timestamp'])
    body=redact(value);turns.append((number,stamp,'Assistant','native UI question card',body))
    retained.append({'record':number,'timestamp':None,'associatedToolRecord':associated['record'],'associatedToolTimestamp':associated['timestamp'],'apiMessageId':item.get('id'),'type':'message','role':'assistant','phase':'native UI question card','text':body})
    native_texts.add(('assistant',value))
  turns.sort(key=lambda x:x[0]);retained.sort(key=lambda x:x['record'])
  if not api_texts.issubset(native_texts):raise RuntimeError('Native API coverage mismatch; retained source requires inspection')
 source=ROOT/(BASE+'.jsonl');source.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in retained))
 method=('Supported native thread/read snapshot, with '+', '.join(str(v)+' '+k for k,v in api_counts.items())+' accessible non-reasoning items, plus supplemental native persisted records for original tool arguments/results and initial project-instructions context.' if api is not None else 'Native thread/read unavailable: '+str(api_error)+'. Supplemental persisted-record fallback only.')
 message_range=(f'Conversation messages 1–{len(turns)}, user messages 1–{sum(t[2]=="User" for t in turns)}, assistant messages 1–{sum(t[2]=="Assistant" for t in turns)}; message timestamps {turns[0][1] if turns else "unavailable"} through {turns[-1][1] if turns else "unavailable"}. Upstream tool-output truncation notices are retained as received; omitted tool text is not reconstructed.')
 crosscheck='cross-checked against the API' if api is not None else 'read from persisted records only (API unavailable)'
 coverage=f'Thread {THREAD}; exported {STAMP}; {CONTEXT}. {method} Canonical readable turns use actual message text and available persisted timestamps, {crosscheck}. Native UI question cards found only in the API are associated with their exact tool call and explicitly have no invented message timestamp. {len(files)} matching files, accessible source records 1–{len(records)}; {len(turns)} user/assistant messages and {len(tools)} tool records. {bad} partial/unreadable records skipped. Writer buffers, unavailable history and later messages are excluded. Internal instructions, reasoning and duplicate state/accounting records are excluded; {state_contexts} standalone generated environment-context records are excluded from conversation turns. Credential-shaped tokens and unrelated private Office document/folder metadata are explicitly redacted. This archive is not claimed complete. {message_range}'
 coverage+=' Reviewed accessible sprint tool images are linked as separate local assets ('+str(len(list(MEDIA.glob('*'))) if MEDIA.exists() else 0)+' unique files); unreviewed/private or inaccessible media is explicitly omitted. This does not restore images absent from the source history.'
 api_nav=(f' · <a href="{BASE}-api.json">Native history API source</a>' if api is not None else '')
 nav=f'<nav><a href="index.html">Snapshot index</a> · <a href="{BASE}-tools.html">Tool activity</a> · <a href="{BASE}.md">Markdown</a> · <a href="{BASE}.jsonl">Structured source</a>{api_nav}</nav>'
 readable_coverage=f'Thread {THREAD}. Exported {STAMP}. {len(turns)} chronological User/Assistant messages. Tool activity is separate. This archive is not claimed complete; writer buffers, later messages and unavailable media are excluded. Explicit redactions and full coverage are recorded in the snapshot index.'
 md=['# E.32 conversation','',readable_coverage,'',f'[Index](index.md) · [HTML]({BASE}.html) · [Tool activity]({BASE}-tools.md)',''];body=nav+'<h1>E.32 conversation</h1><p>'+html.escape(readable_coverage)+'</p>'
 for n,stamp,role,phase,value in turns:
  label=f'{role} · {stamp}'+(' · '+phase if phase else '')
  md.extend(['## '+label,'',message_markdown(value),'',f'[Associated tool timeline, source record {n}]({BASE}-tools.md)',''])
  body+=f'<article id="r{n}"><h2>{html.escape(label)}</h2><div style="white-space:pre-wrap">{html.escape(value)}</div><a href="{BASE}-tools.html#r{n}">Tool timeline near source record {n}</a></article>'
 # Tool anchors for every conversation record keep association links valid.
 toolmd=['# E.32 tool activity','',coverage,'',f'[Conversation]({BASE}.md) · [HTML]({BASE}-tools.html)',''];toolhtml=f'<nav><a href="{BASE}.html">Conversation</a> · <a href="index.html">Index</a></nav><h1>Tool activity</h1>'
 for entry in sorted([(n,'message',stamp,role,value) for n,stamp,role,phase,value in turns]+[(n,label,stamp,name,value) for n,stamp,name,label,value in tools]):
  n,label,stamp,name,value=entry
  if label=='message':toolhtml+=f'<p id="r{n}"><a href="{BASE}.html#r{n}">{html.escape(name)} message · source record {n}</a></p>';continue
  title=f'{name} {label} · {stamp} · source record {n}'
  fence='`'*max(3,max([len(m.group())+1 for m in re.finditer(r'`{3,}',value)]+[3]))
  toolmd.extend(['## '+title,'',fence+'text',value,fence,''])
  media_links=''.join('<p><a href="'+html.escape(rel)+'"><img loading="lazy" style="max-width:100%;height:auto" src="'+html.escape(rel)+'" alt="Actual returned sprint tool image"></a></p>' for rel in re.findall(r'\[Returned sprint image\]\(('+re.escape(MEDIA.name)+r'/[a-f0-9]{64}\.(?:png|jpg|webp))\)',value))
  toolhtml+=f'<details id="r{n}"><summary>{html.escape(title)}</summary><pre>{html.escape(value)}</pre>{media_links}</details>'
 (ROOT/(BASE+'.md')).write_text('\n'.join(md));(ROOT/(BASE+'.html')).write_text(page('E.32 conversation',body))
 (ROOT/(BASE+'-tools.md')).write_text('\n'.join(toolmd));(ROOT/(BASE+'-tools.html')).write_text(page('E.32 tool activity',toolhtml))
 # Retain readable native API tool details too: these can expose richer
 # command output than the bounded outer tool return. Keep actual API order.
 if api is not None:
  am=['# Native API tool activity','',coverage,'',f'[Conversation]({BASE}.md) · [Returned tool timeline]({BASE}-tools.md)','']
  ah=f'<nav><a href="{BASE}.html">Conversation</a> · <a href="{BASE}-tools.html">Returned tool timeline</a> · <a href="index.html">Index</a></nav><h1>Native API tool activity</h1>'
  previous=None;ordinal=0
  for turn in api['thread'].get('turns',[]):
   for item in turn.get('items',[]):
    kind=item.get('type')
    if kind in ('userMessage','agentMessage'):
     role='User' if kind=='userMessage' else 'Assistant';value=text(item.get('content',[])) if kind=='userMessage' else item.get('text','')
     previous=next((v[0] for v in turns if v[2]==role and v[4].strip()==value.strip()),None);continue
    if kind not in ('commandExecution','mcpToolCall','webSearch','imageView','fileChange'):continue
    ordinal+=1;label=f"{ordinal}. {kind} · native item {item.get('id','unavailable')}";value=pretty(item)
    association=(f'[Preceding conversation message]({BASE}.md)' if previous is not None else 'No preceding accessible message association')
    fence='`'*max(3,max([len(m.group())+1 for m in re.finditer(r'`{3,}',value)]+[3]))
    am.extend(['## '+label,'',association,'',fence+'text',value,fence,''])
    nav=(f'<a href="{BASE}.html#r{previous}">Preceding conversation message</a>' if previous is not None else 'No preceding accessible message association')
    ah+='<details><summary>'+html.escape(label)+'</summary>'+nav+'<pre>'+html.escape(value)+'</pre></details>'
  (ROOT/(BASE+'-api-tools.md')).write_text('\n'.join(am));(ROOT/(BASE+'-api-tools.html')).write_text(page('Native API tool activity',ah))
  # Link the supplemental details from the main two readable views.
  for suffix in ['.md','-tools.md']:
   f=ROOT/(BASE+suffix);f.write_text(f.read_text()+f'\n[Supplemental native API tool activity]({BASE}-api-tools.md)\n')
  for suffix in ['.html','-tools.html']:
   f=ROOT/(BASE+suffix);f.write_text(f.read_text()+f'<p><a href="{BASE}-api-tools.html">Supplemental native API tool activity</a></p>')
 manifest=ROOT/'snapshots.json';snapshots=json.loads(manifest.read_text()) if manifest.exists() else []
 snapshots.append({'api':api is not None,'base':BASE,'thread':THREAD,'exported':STAMP,'context':CONTEXT,'coverage':coverage});manifest.write_text(json.dumps(snapshots,indent=2)+'\n')
 idx=['# E.32 chat archive','', '[Export method and coverage](export-method.md)','', 'Accessible native history snapshots; coverage and limitations are stated for every snapshot. No reconstruction or completeness claim.',''];ih='<h1>E.32 chat archive</h1><p><a href="export-method.md">Export method and coverage</a></p>'
 for s in snapshots:
  b=s['base'];idx.extend([f'## {b}','',s['coverage'],'',f'[Conversation Markdown]({b}.md) · [HTML]({b}.html) · [Tools Markdown]({b}-tools.md) · [Tools HTML]({b}-tools.html) · [Structured source]({b}.jsonl)'+(f' · [Native history API source]({b}-api.json)' if s.get('api') else '')+(f' · [Native tools Markdown]({b}-api-tools.md) · [Native tools HTML]({b}-api-tools.html)' if (ROOT/(b+'-api-tools.md')).exists() else ''),''])
  ih+='<article><h2>'+html.escape(b)+'</h2><p>'+html.escape(s['coverage'])+'</p>'+ ' · '.join(f'<a href="{b}{suffix}">{label}</a>' for suffix,label in [('.md','Markdown'),('.html','HTML'),('-tools.md','Tools Markdown'),('-tools.html','Tools HTML'),('.jsonl','Structured source')]+([('-api.json','Native history API source')] if s.get('api') else [])+([('-api-tools.md','Native tools Markdown'),('-api-tools.html','Native tools HTML')] if (ROOT/(b+'-api-tools.md')).exists() else []))+'</article>'
 (ROOT/'index.md').write_text('\n'.join(idx));(ROOT/'index.html').write_text(page('E.32 chat archive',ih))
 for view in ROOT.glob("*"):
  if view.suffix in (".md", ".html"):
   view.write_text("\n".join(line.rstrip() for line in view.read_text().splitlines())+"\n")
 print(coverage)
if __name__=='__main__':main()
