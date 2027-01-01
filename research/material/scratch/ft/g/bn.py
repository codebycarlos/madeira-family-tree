import json,subprocess,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1]
r=subprocess.run(['./fetch.py',f'{B}/descriptions/{b}/digitalobjects'],capture_output=True)
if r.returncode: sys.exit(r.stderr.decode())
fs=[x for o in json.loads(r.stdout) for x in (o.get('Files') or [])]
for w in sys.argv[2:]:
    m=[x for x in fs if x['Name'].endswith((f'_{w}.jpg',)) or x['Name']==w+'.jpg']
    if not m: print('none',w,len(fs),[x['Name'] for x in fs[:5]]); continue
    p=f'g/b{b}-{w}.jpg'; q=subprocess.run(['./fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':m[0]['DisseminationURL']}),p],capture_output=True); print(p,q.stderr.decode())
