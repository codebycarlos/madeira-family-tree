"""g.py BOOK N... : fetch images by index (polite, cached), print paths"""
import json,sys,os,urllib.parse,time
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1]
d=json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects'))
f=sorted([x for o in d for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(b,len(f),f[0]['Name'],f[-1]['Name'])
for n in map(int,sys.argv[2:]):
    p=f'/private/tmp/claude-501/s/941281921152/scratchpad/ft/t22/{b}-{n:03d}.jpg'
    if not os.path.exists(p):
        time.sleep(2)
        open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']})))
    print(p,f[n]['Name'])
