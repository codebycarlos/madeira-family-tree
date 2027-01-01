#!/bin/bash
# g.sh ID... : fetch entry scan through fetch.py
cd /private/tmp/claude-501/s/941281921152/scratchpad/ft
for i in "$@"; do python3 - $i <<'P'
import sys,json,subprocess,urllib.parse,os
i=sys.argv[1];B='https://arquivo-abm.madeira.gov.pt/api'
r=subprocess.run(['./fetch.py',f'{B}/descriptions/{i}/digitalobjects'],capture_output=True)
if r.returncode: sys.exit(r.stderr.decode())
ids=[]
def w(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION'):ids.append(v)
            else:w(v)
    elif isinstance(o,list):
        for v in o:w(v)
w(json.loads(r.stdout))
for k,v in enumerate(dict.fromkeys(ids),1):
    if k>3:break
    p=f'crop_dp/{i}-{k}.jpg'
    r=subprocess.run(['./fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v}),p],capture_output=True)
    print(p,r.returncode,r.stderr[-100:])
P
done
sips -g pixelWidth -g pixelHeight $(for i in "$@"; do ls crop_dp/$i-*.jpg; done)
