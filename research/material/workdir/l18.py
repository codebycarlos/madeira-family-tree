import json,subprocess,sys,urllib.parse,os
b=sys.argv[1]; fs=[x for o in json.load(open(f'crop_l16/b{b}.json')) for x in o.get('Files') or []]
for n in sys.argv[2:]:
    f=next(x for x in fs if x['Name'] in (n+'.jpg', n.zfill(4)+'.jpg')); p=f'crop_l16/{b}-{n}.jpg'
    if not os.path.exists(p): subprocess.check_call(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':f['DisseminationURL']}),p])
    print(p)
