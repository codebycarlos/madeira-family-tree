import json,sys,subprocess,urllib.parse,os
b=sys.argv[1]
f=sorted([x for o in json.load(open(f'crop_w/{b}.json')) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
for n in map(int,sys.argv[2:]):
    p=f'img/w{b}-{n:04d}.jpg'
    if not os.path.exists(p): subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']}),p],check=True)
    print(p,f[n]['Name'],flush=True)
