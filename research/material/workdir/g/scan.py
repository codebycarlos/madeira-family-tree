import json,subprocess,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def walk(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for i in sys.argv[1:]:
    b=subprocess.run(['./fetch.py',f'{B}/descriptions/{i}/digitalobjects'],capture_output=True)
    if b.returncode: print(i,b.stderr.decode()); continue
    ids=list(dict.fromkeys(walk(json.loads(b.stdout)))); print(i,len(ids),[x[-50:] for x in ids[:4]])
    for k,v in enumerate(ids[:4],1):
        p=f'g/{i}-{k}.jpg'
        r=subprocess.run(['./fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v}),p],capture_output=True); print(p,r.stderr.decode())
