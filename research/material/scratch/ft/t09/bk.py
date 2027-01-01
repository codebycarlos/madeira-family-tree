import json,sys,os,time,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
D=os.path.dirname(os.path.abspath(__file__))
b=sys.argv[1]
d=json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects'))
f=sorted([x for o in d for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(b,len(f),f[0]['Name'] if f else '',f[-1]['Name'] if f else '')
for n in map(int,sys.argv[2:]):
    p=f'{D}/{b}-{n:03d}.jpg'
    if not os.path.exists(p):
        time.sleep(2.2); open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']})))
    print(p,f[n]['Name'])
