import json,sys,subprocess,urllib.parse,os
H='/private/tmp/claude-501/s/941281921152/scratchpad/ft/'
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1]; j=f'{H}img/pdsb-{b}.json'
if not os.path.exists(j): subprocess.run([H+'fetch.py',f'{B}/descriptions/{b}/digitalobjects',j],check=True)
f=sorted([x for o in json.load(open(j)) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
if len(sys.argv)==2: print([x['Name'] for x in f])
for n in sys.argv[2:]:
    x=[y for y in f if y['Name']==n+'.jpg'][0]; p=f'{H}pdsb/{b}-{n}.jpg'
    subprocess.run([H+'fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']}),p],check=True); print(p)
