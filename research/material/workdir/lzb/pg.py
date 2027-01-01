import json,subprocess,sys,urllib.parse,os
b=sys.argv[1]
f={x['Name'].rsplit('.',1)[0]:x for o in json.load(open(f'lzb/do{b}.json')) for x in (o.get('Files') or [])}
for n in sys.argv[2:]:
    p=f'lzb/{b}-{n}.jpg'
    if os.path.exists(p): continue
    r=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']}),p],capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode())
    print(p,flush=True)
