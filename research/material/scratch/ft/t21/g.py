import sys,json,time,urllib.parse,urllib.request,os
B='https://arquivo-abm.madeira.gov.pt/api'
fs={x['Name']:x for o in json.load(open('do5242.json')) for x in o['Files']}
for n in sys.argv[1:]:
    if os.path.exists(n): continue
    time.sleep(3)
    req=urllib.request.Request(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}),headers={'User-Agent':'family-history-research'})
    open(n,'wb').write(urllib.request.urlopen(req,timeout=90).read())
