import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def g(u): time.sleep(6); return urllib.request.urlopen(u,timeout=90).read()
ent,names=sys.argv[1],sys.argv[2:]
p=json.loads(g(f'{B}/descriptions/{ent}'))['Parent']; print('parent',p)
d=json.loads(g(f'{B}/descriptions/{p}/digitalobjects'))
fs={x['Name']:x for o in d for x in o['Files']}
print(len(fs),list(fs)[:4])
for n in names:
    if n in fs:
        open(f'img/b{p}-{n}','wb').write(g(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}))); print(f'img/b{p}-{n}')
    else: print('missing',n)
