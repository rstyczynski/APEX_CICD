"""Actual APEX HTTP form integration checks; does not drive or render a browser."""
import html,http.cookiejar,json,re,urllib.parse,urllib.request
from pathlib import Path
BASE='http://127.0.0.1:8184/ords/'
ROOT=Path(__file__).parent

def main():
 secret=Path('/private/tmp/e24-ui-password');assert secret.stat().st_mode&0o077==0
 password=secret.read_text();op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
 def resolve(response):
  if response.lstrip().startswith('{'):
   data=json.loads(response)
   if 'redirectURL' in data:
    url=urllib.parse.urljoin(BASE,data['redirectURL']);u=urllib.parse.urlsplit(url)
    if u.scheme!='http' or u.netloc!='127.0.0.1:8184':raise RuntimeError('Unexpected native redirect origin')
    return op.open(url,timeout=40).read().decode()
  return response
 def post(page,request,items):
  def byname(k):
   m=re.search(r'name="'+re.escape(k)+r'" value="([^"]*)"',page)
   if not m:raise RuntimeError('Native form field unavailable: '+k)
   return html.unescape(m[1])
  def byid(k):
   m=re.search(r'id="'+re.escape(k)+r'" value="([^"]*)"',page) or re.search(r'value="([^"]*)" id="'+re.escape(k)+'"',page)
   return html.unescape(m[1]) if m else ''
  fields={k:byname(k) for k in ['p_flow_id','p_flow_step_id','p_instance','p_page_submission_id']}
  fields.update(p_request=request,p_reload_on_submit='S',p_json=json.dumps({'pageItems':{'itemsToSubmit':[{'n':n,'v':v} for n,v in items],'protected':byid('pPageItemsProtected'),'rowVersion':byid('pPageItemsRowVersion')},'salt':byid('pSalt')}))
  return resolve(op.open(BASE+'wwv_flow.accept',urllib.parse.urlencode(fields).encode(),timeout=40).read().decode())
 page=op.open(BASE+'f?p=812103:1',timeout=40).read().decode()
 page=post(page,'LOGIN',[('P9999_USERNAME','E24_USER'),('P9999_PASSWORD',password),('P9999_REMEMBER','N')])
 if 'P1_REQUEST_KEY' not in page or 'P9999_PASSWORD' in page:raise RuntimeError('Native login did not reach actual target form')
 page=post(page,'SUBMIT_REQUEST',[('P1_COUNTRY','PL'),('P1_REQUEST_KEY','E24-ROUNDTRIP-HTTP-01'),('P1_TEXT','APEXlang round trip')])
 if 'Greeting request saved.' not in page:raise RuntimeError('Native success response missing; no response/session secrets logged')
 page=post(page,'SUBMIT_REQUEST',[('P1_COUNTRY','PL'),('P1_REQUEST_KEY','E24-ROUNDTRIP-HTTP-01'),('P1_TEXT','APEXlang round trip')])
 if 'ORA-20403' not in page:raise RuntimeError('Duplicate refusal response missing')
 page=post(page,'SUBMIT_REQUEST',[('P1_COUNTRY','DE'),('P1_REQUEST_KEY','E24-ROUNDTRIP-HTTP-DENIED'),('P1_TEXT','Denied text')])
 if 'ORA-20402' not in page:raise RuntimeError('Country permission refusal response missing')
 result={'method':'Real authenticated HTTP form posts to the native APEX server; no rendered browser or screenshot claim','application':812103,'workspace':'E24_TARGET_APP','actor':'E24_USER','observations':['Authenticated native target form reached','Greeting request saved.','ORA-20403 duplicate refused','ORA-20402 country denied'],'request':'E24-ROUNDTRIP-HTTP-01','expectedGreeting':'Hello APEXlang round trip','databaseAssertion':'Separate native SQL checks exact pair and absent denied row','secrets':'Password, cookies, hidden fields, CSRF/session tokens and raw HTML are not retained'}
 (ROOT/'tests/native-http-roundtrip.json').write_text(json.dumps(result,indent=2)+'\n')
 print('PASS actual target HTTP login, page-process submission, duplicate refusal and country denial; database assertions follow separately')
if __name__=='__main__':main()
