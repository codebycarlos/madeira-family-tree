import json,sys,time,urllib.request,urllib.parse,os
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u): time.sleep(6); return urllib.request.urlopen(u,timeout=90).read()
par=sys.argv[1]; want=sys.argv[2:]
def walk(o):
    if isinstance(o,dict):
        if o.get('DisseminationURL') and o.get('Name'): yield o['Name'],o['DisseminationURL']
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for n,u in walk(json.loads(get(f'{B}/descriptions/{par}/digitalobjects'))):
    if any(n.endswith('_'+w+'.jpg') or n==w+'.jpg' for w in want):
        p=f'img/B{par}-{n}'
        if not os.path.exists(p): open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':u})))
        print(p)
