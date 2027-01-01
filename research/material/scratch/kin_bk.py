import sys,json,os,time,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u): time.sleep(3); return fetch(u)
for i in []:
    d=json.loads(get(f'{B}/descriptions/{i}'))
    print(i,{k:d.get(k) for k in ('Parent','ParentId','PhysicalLocation')})
    p=d.get('Parent'); p=p.get('Id') or p.get('ID') if isinstance(p,dict) else p or d.get('ParentId')
    o=json.loads(get(f'{B}/descriptions/{p}/digitalobjects'))
    f=sorted([x for q in o for x in (q.get('Files') or [])],key=lambda x:x['Name'])
    print(p,len(f),[x['Name'] for x in f[:4]],[x['Name'] for x in f[70:80]])

def grab(p,names):
    o=json.loads(get(f'{B}/descriptions/{p}/digitalobjects'))
    f={x['Name']:x for q in o for x in (q.get('Files') or [])}
    os.makedirs('/private/tmp/claude-501/s/941281921152/scratchpad/kin',exist_ok=True)
    for n in names:
        out=f'/private/tmp/claude-501/s/941281921152/scratchpad/kin/{p}-{n}'
        open(out,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']})));print(out)
