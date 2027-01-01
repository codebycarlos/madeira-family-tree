import json,subprocess,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def g(u,o=None):
    r=subprocess.run(['./fetch.py',u]+([o] if o else []),capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode())
    return r.stdout
def walk(o):
    if isinstance(o,dict):
        if o.get('DisseminationURL') and o.get('Name'): yield o['Name'],o['DisseminationURL']
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
i=sys.argv[1]; want=sys.argv[2:]
for n,u in dict.fromkeys(walk(json.loads(g(f'{B}/descriptions/{i}/digitalobjects')))):
    if not want or any(n.endswith('_'+w+'.jpg') or n==w+'.jpg' for w in want):
        p=f'nor/img/{i}-{n}'; g(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':u}),p); print(p)
