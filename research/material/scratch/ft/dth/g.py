#!/usr/bin/env python3
"""g.py BOOK IMG [IMG..]: save named images of a death book via fetch.py; negative = from the end"""
import sys,os,json,urllib.parse
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(H))
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1]
f=sorted([x for o in json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects')) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(b,len(f),'images')
for a in sys.argv[2:]:
    x=f[int(a)] if a.startswith('-') else next(y for y in f if y['Name'].split('.')[0].lstrip('0')==a.lstrip('0'))
    p=f"{H}/{b}-{x['Name']}"
    open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']})));print(p)
