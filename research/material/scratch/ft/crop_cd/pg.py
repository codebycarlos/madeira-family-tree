import json,os,sys,urllib.parse
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(H))
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1];lo,hi=int(sys.argv[2]),int(sys.argv[3])
f={x['Name'].split('.')[0].lstrip('0'):x for o in json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects')) for x in (o.get('Files') or [])}
print(b,len(f),flush=True)
for n in range(lo,hi+1):
    x=f.get(str(n))
    if not x: print('none',n);continue
    p=f'{H}/{b}-{n:03d}.jpg'
    if not os.path.exists(p):
        d=fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']}))
        open(p,'wb').write(d)
    print(p,flush=True)
