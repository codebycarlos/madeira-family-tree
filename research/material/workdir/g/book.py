import json,subprocess,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def f(u,*a): return subprocess.run(['./fetch.py',u,*a],capture_output=True)
b=sys.argv[1]
r=f(f'{B}/descriptions/{b}/digitalobjects')
if r.returncode: sys.exit(r.stderr.decode())
fs=sorted([x for o in json.loads(r.stdout) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(len(fs),[x['Name'] for x in fs[:6]],[x['Name'] for x in fs[-3:]])
for n in map(int,sys.argv[2:]):
    p=f'g/b{b}-{n:04d}.jpg'; r=f(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}),p); print(p,fs[n]['Name'],r.stderr.decode())
