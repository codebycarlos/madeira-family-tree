import json,sys,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1]
f=sorted([x for o in json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects')) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(len(f),flush=True)
for n in map(int,sys.argv[2:]):
    p=f'crop_alho/b{b}-{n:04d}.jpg'; open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']}))); print(p,flush=True)
