"""Allow only exact reviewed sprint image bytes/pixels from accessible tool history."""
from pathlib import Path
import base64,hashlib,io,json,os
from PIL import Image,ImageChops
root=Path(__file__).resolve().parents[2];chat=Path(__file__).parent/'chat';p=chat/'media-policy.json';policy=json.loads(p.read_text());approved={v['sha256']:v for v in policy['images']}
def pixel(im):
 rgb=im.convert('RGB');return str(rgb.size)+hashlib.sha256(rgb.tobytes()).hexdigest()
known={v['pixelIdentity'] for v in approved.values()}
for folder in [root/'progress/E.21/screenshots',root/'.local-apex/e21-deck',root/'.local-apex/e21-deck-corrections']:
 for f in folder.rglob('*.png'):
  try:known.add(pixel(Image.open(f)))
  except Exception:pass
unknown=[];references=0
for source in (Path.home()/'.codex/sessions').rglob('*'+os.environ['CODEX_THREAD_ID']+'*.jsonl'):
 for n,line in enumerate(source.open(),1):
  try:record=json.loads(line)
  except ValueError:continue
  if record.get('type')!='response_item' or record.get('payload',{}).get('type')not in ['function_call_output','custom_tool_call_output']:continue
  def walk(v):
   global references
   if isinstance(v,dict):
    if v.get('type') in ['image','image_url','input_image'] and str(v.get('image_url','')).startswith('data:'):
     references+=1;data=base64.b64decode(v['image_url'].split(',',1)[1]);digest=hashlib.sha256(data).hexdigest();im=Image.open(io.BytesIO(data));rgb=im.convert('RGB');box=ImageChops.difference(rgb,Image.new('RGB',rgb.size,(0,0,0))).getbbox();identity=pixel(im)
     if digest in approved or identity in known or (box and pixel(im.crop(box)) in known):approved[digest]={'sha256':digest,'pixelIdentity':identity,'sourceRecord':n,'review':'Exact reviewed sprint gallery/render or previously individually reviewed image; no content synthesis.'}
     else:unknown.append({'sourceRecord':n,'sha256':digest,'size':im.size})
    for child in v.values():walk(child)
   elif isinstance(v,list):
    for child in v:walk(child)
   elif isinstance(v,str) and v.lstrip().startswith(('{','[')):
    try:walk(json.loads(v))
    except(ValueError,RecursionError):pass
  walk(record['payload'])
policy['images']=list(approved.values());p.write_text(json.dumps(policy,indent=2)+'\n');result={'references':references,'approvedByteIdentities':len(approved),'unreviewed':unknown,'method':'Exact byte/pixel or black-letterbox-crop match to reviewed sprint media. Unknown media is not approved.'};(chat.parent/'tests/chat-media-coverage.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));raise SystemExit(bool(unknown))
