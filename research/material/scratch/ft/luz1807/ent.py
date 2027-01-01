import json,sys,subprocess,urllib.parse,os
H='/private/tmp/claude-501/s/941281921152/scratchpad/ft/'
B='https://arquivo-abm.madeira.gov.pt/api'
for i in sys.argv[1:]:
    r=subprocess.run([H+'fetch.py',f'{B}/descriptions/{i}/digitalobjects'],capture_output=True)
    if r.returncode: print(i,'ERR',r.stderr.decode()); continue
    f=sorted([x for o in json.loads(r.stdout) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
    for k,x in enumerate(f[:4],1):
        p=f'{H}luz1807/{i}-{k}.jpg'
        subprocess.run([H+'fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']}),p]); print(p,x['Name'])
