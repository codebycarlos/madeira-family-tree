import json,sys,time,os,subprocess,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api';FT='/private/tmp/claude-501/s/941281921152/scratchpad/ft'
sys.path.append(FT)
from fetch import fetch
def get(u): time.sleep(2.2); return fetch(u)
def walk(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for i in sys.argv[1:]:
    old=[f'{FT}/img/{i}-{k}.jpg' for k in range(1,7) if os.path.exists(f'{FT}/img/{i}-{k}.jpg')]
    if old: print(*old); continue
    ids=list(dict.fromkeys(walk(json.loads(get(f'{B}/descriptions/{i}/digitalobjects')))))
    for k,v in enumerate(ids[:3],1):
        p=f'img/{i}-{k}.jpg'
        open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v})));print(os.path.abspath(p))
