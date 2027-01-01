import json,subprocess,urllib.parse,sys
f=json.load(open('do48721.json'))[0]['Files'] if sys.argv[1]=='m' else None
B='https://arquivo-abm.madeira.gov.pt/api'
for n in sys.argv[2:]:
    for x in f:
        if x['Name'].startswith(n+'.'):
            p=f'crop_dp/m{n}.jpg';r=subprocess.run(['./fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']}),p],capture_output=True);print(p,r.returncode,r.stderr[-100:])
