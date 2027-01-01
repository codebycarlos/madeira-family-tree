import json,sys,urllib.parse,subprocess,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
f={x['Name']:x for o in json.load(open('img/book41777.json')) for x in (o.get('Files') or [])}
if len(sys.argv)==1: print(len(f),sorted(f)[:4],sorted(f)[-2:]); print(list(f.values())[0])
for n in sys.argv[1:]:
    k=[a for a in f if a.rsplit('.',1)[0].endswith(n.zfill(4))]
    out=f'crop_folios/p{n}.jpg'
    subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[k[0]]['DisseminationURL']}),out],check=True)
    print(out,k)
