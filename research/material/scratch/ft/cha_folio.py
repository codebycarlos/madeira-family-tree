import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
d=json.load(open('img/42525.json'))
fs={x['Name']:x for o in d for x in o['Files']}
for n in sys.argv[1:]:
    if n not in fs: print('missing',n); continue
    time.sleep(6)
    open('img/b493-'+n,'wb').write(urllib.request.urlopen(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}),timeout=90).read()); print('img/b493-'+n)
