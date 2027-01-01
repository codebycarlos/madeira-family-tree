import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
e=sys.argv[1]
fs={x['Name']:x for o in json.load(open(f'img/vf-{e}.json')) for x in o['Files']}
for n in sys.argv[2:]:
    time.sleep(6); open(f'img/vf-{e}-{n}','wb').write(urllib.request.urlopen(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}),timeout=90).read()); print(n)
