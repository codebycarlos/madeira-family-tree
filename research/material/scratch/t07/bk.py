import json,sys,time,re
sys.path.append('/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
def get(u): time.sleep(2.2); return json.loads(fetch(u))
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/'
for i in (166305,166486,166650):
    d=get(B+str(i)); d=d.get('Item',d); p=d.get('Parent'); print(i,p if not isinstance(p,dict) else (p.get('ID'),p.get('UnitTitle')))
    pid=p['ID'] if isinstance(p,dict) else p
    o=get(B+f'{pid}/digitalobjects'); s=json.dumps(o); print(len(s), re.findall(r'"(?:FileName|Name|Title|OriginalFileName)": "([^"]*)"',s)[:12])
