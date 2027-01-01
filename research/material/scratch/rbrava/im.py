import sys,json,subprocess,urllib.parse,os
FT='/private/tmp/claude-501/s/941281921152/scratchpad/ft'; B='https://arquivo-abm.madeira.gov.pt/api'; OUT='/private/tmp/claude-501/s/941281921152/scratchpad/rbrava/'
def f(u,o=None):
    r=subprocess.run([FT+'/fetch.py',u]+([o] if o else []),capture_output=True,cwd=FT)
    if r.returncode: print('ERR',r.stderr.decode()[-200:])
    return r.stdout
def walk(o):
    if isinstance(o,dict):
        if o.get('DisseminationURL') and o.get('Name'): yield o['Name'],o['DisseminationURL']
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
i=sys.argv[1]; want=sys.argv[2:]
l=list(dict.fromkeys(walk(json.loads(f(f'{B}/descriptions/{i}/digitalobjects') or '[]'))))
print(i,len(l),'images',[n for n,_ in l[:3]],[n for n,_ in l[-2:]])
sel=[(n,u) for n,u in l if any(n.split('.')[0].endswith(w) for w in want)] if want else (l if len(l)<=4 else [])
for n,u in sel:
    p=f'{OUT}{i}-{n}'
    if not os.path.exists(p): f(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':u}),p)
    print(p,os.path.exists(p) and os.path.getsize(p))
