# entry IDs, or bBOOK:N  -> scans through fetch.py
import json,subprocess,sys,os,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def f(u,o=None):
    r=subprocess.run(['./fetch.py',u]+([o] if o else []),capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode())
    return r.stdout
for a in sys.argv[1:]:
    if a[0]=='b':
        b,ns=a[1:].split(':'); L=f'img/book{b}.json'
        d=json.load(open(L)) if os.path.exists(L) else json.loads(f(f'{B}/descriptions/{b}/digitalobjects'))
        want=[int(x) for x in ns.split(',')]
    else: d=json.loads(f(f'{B}/descriptions/{a}/digitalobjects')); want=None; b=a
    fs=sorted([x for o in d for x in (o.get('Files') or [])],key=lambda x:x['Name'])
    if want is None: want=range(min(len(fs),4))
    print(a,len(fs))
    for n in want:
        p=f'crop_sc/{b}-{n:04d}.jpg'
        if not os.path.exists(p): f(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}),p)
        print(p,fs[n]['Name'])
