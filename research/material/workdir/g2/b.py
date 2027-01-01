import json,sys,urllib.parse
sys.path.insert(0,'.')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
def files(b):
    return sorted([x for o in json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects')) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
if sys.argv[1]=='parent':
    for i in sys.argv[2:]:
        d=json.loads(fetch(f'{B}/descriptions/{i}')); p=d.get('Parent'); print(i,p if not isinstance(p,dict) else {k:p.get(k) for k in('ID','CompleteUnitId','UnitTitle','PhysLoc')},{k:v for k,v in d.items() if 'arent' in k and k!='Parent'})
elif sys.argv[1]=='list':
    for b in sys.argv[2:]:
        f=files(b); print(b,len(f),[x['Name'] for x in f[:6]],[x['Name'] for x in f[-3:]])
else:
    f=files(sys.argv[1])
    for n in map(int,sys.argv[2:]):
        p=f'g2/b{sys.argv[1]}-{n:04d}.jpg'; open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']}))); print(p,f[n]['Name'])
