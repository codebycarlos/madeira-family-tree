import json,sys,os,time,urllib.parse
sys.path.insert(0,'.')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1]
d=json.load(open(f't20/o{b}.json'))
f=sorted([x for o in d for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(b,len(f),f[0]['Name'],f[-1]['Name'])
for n in map(int,sys.argv[2:]):
    if n<0:n+=len(f)
    p=f't20/{b}-{n:03d}.jpg'
    if not os.path.exists(p):
        time.sleep(2); open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']})))
    print(p,f[n]['Name'])
