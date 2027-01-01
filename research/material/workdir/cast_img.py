import json,subprocess,sys,os,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u,*o):
    r=subprocess.run(['./fetch.py',u,*o],capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode())
    return r.stdout
def walk(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for i in sys.argv[1:]:
    ids=list(dict.fromkeys(walk(json.loads(get(f'{B}/descriptions/{i}/digitalobjects')))))
    for k,v in enumerate(ids[:3],1):
        p=f'img/{i}-{k}.jpg'
        if not os.path.exists(p): get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v}),p)
        print(p)
