"""Assert a specifically evidenced live insufficient-write refusal, never an API outage."""
import json,sys

def permission_refusal(report,repository):
 return (report.get('ready') is False
         and any(c.get('stage')=='github' and c.get('status')=='failed' and c.get('api_response')=='success' and c.get('repository')==repository and c.get('permission')=='write' and c.get('granted') is False for c in report.get('checks',[]))
         and any(c.get('stage')=='git' and c.get('status')=='passed' and c.get('resource')=='HTTPS '+repository for c in report.get('checks',[])))

if __name__=='__main__':
 assert permission_refusal(json.load(open(sys.argv[1])),sys.argv[2]),'A live successful repository API response with absent write authority and passing selected Git transport is required.'
 print('REAL_CONTENTS_READ_TOKEN_PUBLICATION_REFUSED; intended repository and working transport verified; no push/reset/deploy attempted')
