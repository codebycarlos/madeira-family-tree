import json,subprocess,sys,urllib.parse
fs={f['Name'][:-4]:f for o in json.load(open('do48721.json')) for f in (o.get('Files') or [])}
for n in sys.argv[1:]:
    p=f'crop_sard/pds{n}.jpg'
    subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}),p]); print(p)
