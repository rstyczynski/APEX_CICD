"""Read only the current thread through the native Codex app-server protocol."""
import json,os,selectors,subprocess,time

def read_history():
 p=subprocess.Popen(['codex','app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1)
 def send(x):p.stdin.write(json.dumps(x)+'\n');p.stdin.flush()
 s=selectors.DefaultSelector();s.register(p.stdout,selectors.EVENT_READ);s.register(p.stderr,selectors.EVENT_READ)
 try:
  send({'jsonrpc':'2.0','id':1,'method':'initialize','params':{'clientInfo':{'name':'e20-history-reader','version':'1.0'},'capabilities':{'experimentalApi':True}}})
  end=time.monotonic()+25;diagnostics=[]
  while time.monotonic()<end:
   for key,_ in s.select(timeout=1):
    line=key.fileobj.readline()
    if not line:
     if p.poll() is not None:raise RuntimeError('native history app-server exited '+str(p.returncode)+'; '+str(diagnostics[-2:]))
     continue
    if key.fileobj is p.stderr:
     if 'failed' in line.lower():diagnostics.append(line.strip())
     continue
    try:r=json.loads(line)
    except ValueError:continue
    if r.get('id')==1:
     if 'error' in r:raise RuntimeError(str(r['error']))
     send({'jsonrpc':'2.0','method':'initialized','params':{}})
     send({'jsonrpc':'2.0','id':2,'method':'thread/read','params':{'threadId':os.environ['CODEX_THREAD_ID'],'includeTurns':True}})
    if r.get('id')==2:
     if 'error' in r:raise RuntimeError(str(r['error']))
     return r['result']
  raise RuntimeError('native thread/read exceeded bounded 25-second read')
 finally:
  s.close();p.terminate()
  try:p.wait(timeout=3)
  except subprocess.TimeoutExpired:p.kill()
