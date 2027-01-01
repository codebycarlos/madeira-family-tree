#!/usr/bin/env python3
"""gaspar_page.py BOOKID n [n...] : save book-level page images (index in file list), 6s apart."""
import json,sys,os,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api';b=sys.argv[1];j=f'img/book{b}.json'
def get(u): time.sleep(6); return urllib.request.urlopen(u,timeout=90).read()
if not os.path.exists(j) or os.path.getsize(j)==0: open(j,'wb').write(get(f'{B}/descriptions/{b}/digitalobjects'))
f=sorted([x for o in json.load(open(j)) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(len(f),'files')
for n in map(int,sys.argv[2:]):
    p=f'img/b{b}-{n:04d}.jpg'
    if not (os.path.exists(p) and os.path.getsize(p)): open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']})))
    print(p,f[n]['Name'])
