"""bk_cg.py BOOK [N...]: list or save images of a parent book, all requests via fetch.py"""
import json,sys,os,urllib.parse
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1]
d=json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects'))
f=sorted([x for o in d for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(b,len(f),f[0]['Name'] if f else '',f[-1]['Name'] if f else '')
os.makedirs('crop_cg',exist_ok=True)
for n in map(int,sys.argv[2:]):
    if n<0:n+=len(f)
    p=f'crop_cg/{b}-{n:03d}.jpg'
    if not os.path.exists(p): open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']})))
    print(p,f[n]['Name'])
