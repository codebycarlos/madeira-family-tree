import json,sys,os,subprocess,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
f=[x for o in json.load(open('pb/do.json')) for x in (o.get('Files') or [])]
for a in sys.argv[1:]:
    m=[x for x in f if x['Name']==a+'.jpg']
    if not m: print('none',a); continue
    p=f'pb/{a}.jpg'
    if not os.path.exists(p): subprocess.run(['./fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':m[0]['DisseminationURL']}),p],check=True)
    print(p)
