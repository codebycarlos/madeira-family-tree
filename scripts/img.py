#!/usr/bin/env python3
"""img.py ID : save an entry's scan pages to ./img/ID-N.jpg and print the paths."""
import json,sys,os,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api';D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.makedirs(D+'/img',exist_ok=True);i=sys.argv[1]
def get(u): time.sleep(6); return urllib.request.urlopen(u,timeout=90).read()
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
ids=list(dict.fromkeys(walk(json.loads(get(f'{B}/descriptions/{i}/digitalobjects')))))
for k,v in enumerate(ids[:6],1):
    p=f'{D}/img/{i}-{k}.jpg'
    if not os.path.exists(p): open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v})))
    print(p)
