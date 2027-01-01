import json,sys,subprocess,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def g(u,o=None): return subprocess.run(['./fetch.py',u]+([o] if o else []),capture_output=True)
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for i in sys.argv[1:]:
    r=g(f'{B}/descriptions/{i}/digitalobjects')
    if r.returncode: print(i,r.stderr.decode()); continue
    for k,v in enumerate(list(dict.fromkeys(walk(json.loads(r.stdout))))[:4],1):
        p=f'nt_img/{i}-{k}.jpg'; r2=g(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v}),p); print(p,r2.returncode,r2.stderr.decode()[:100])
