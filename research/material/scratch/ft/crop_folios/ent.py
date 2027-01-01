import json,sys,urllib.parse,subprocess,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B='https://arquivo-abm.madeira.gov.pt/api'
for i in sys.argv[1:]:
    r=subprocess.run(['./fetch.py',f'{B}/descriptions/{i}/digitalobjects'],capture_output=True)
    if r.returncode: print(i,r.stderr.decode()); sys.exit(1)
    fs=[x for o in json.loads(r.stdout) for x in (o.get('Files') or [])]
    for k,x in enumerate(fs[:3],1):
        out=f'crop_folios/e{i}-{k}.jpg'
        subprocess.run(['./fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']}),out],check=True)
        print(out,x['Name'],len(fs))
