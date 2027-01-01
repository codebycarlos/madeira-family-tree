import json,subprocess,sys,urllib.parse
b=sys.argv[1]; s=json.load(open(f'bookdo-castanho-{b}.json'))
F={x['Name']:x['DisseminationURL'] for o in (s if isinstance(s,list) else [s]) for x in o['Files']}
for n in sys.argv[2:]:
    k=[x for x in F if x.endswith(n+'.jpg')][0]
    p=f'crop_castanho/{b}-{n}.jpg'
    subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':F[k]}),p]); print(p)
