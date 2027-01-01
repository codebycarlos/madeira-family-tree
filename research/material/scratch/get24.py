import json,sys,time,urllib.request,urllib.parse,os
B='https://arquivo-abm.madeira.gov.pt/api'
out='/private/tmp/claude-501/s/941281921152/scratchpad/ft/t24'
def g(u):
    time.sleep(2.5); return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'family-history-research'}),timeout=90).read()
for i in sys.argv[1:]:
    d=json.loads(g(f'{B}/descriptions/{i}/digitalobjects'))
    fs=[x for o in d for x in o['Files']]
    print(i,[x['Name'] for x in fs])
    for n,x in enumerate(fs[:2]):
        open(f'{out}/{i}-{n}.jpg','wb').write(g(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']})))
