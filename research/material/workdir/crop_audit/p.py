import json,sys,subprocess,urllib.parse,os
b=sys.argv[1]; B='https://arquivo-abm.madeira.gov.pt/api'
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
j=f'crop_audit/do{b}.json'
if not os.path.exists(j): subprocess.run(['./fetch.py',f'{B}/descriptions/{b}/digitalobjects',j],check=True)
f=sorted([x for o in json.load(open(j)) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(b,len(f),[x['Name'] for x in f[:3]],[x['Name'] for x in f[-2:]])
for n in sys.argv[2:]:
    c=[x for x in f if x['Name'].rsplit('.',1)[0].endswith(n)]
    p=f'crop_audit/{b}-{n}.jpg'
    subprocess.run(['./fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':c[0]['DisseminationURL']}),p],check=True); print(p,c[0]['Name'])
