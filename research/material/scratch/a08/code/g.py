import sys,os,json,time,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api';D='/private/tmp/claude-501/s/941281921152/scratchpad/a08/img'
def walk(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for i in sys.argv[1:]:
    time.sleep(2)
    ids=list(dict.fromkeys(walk(json.loads(fetch(f'{B}/descriptions/{i}/digitalobjects')))))
    for k,v in enumerate(ids[:3],1):
        p=f'{D}/{i}-{k}.jpg'
        time.sleep(2)
        open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v})));print(p,len(ids))
