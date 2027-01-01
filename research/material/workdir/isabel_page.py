import json,sys,time,urllib.request,urllib.parse,os
D='/private/tmp/claude-501/s/941281921152/scratchpad/ft/'
book,ns=sys.argv[1],map(int,sys.argv[2:])
f=D+f'isabel-{book}.json'
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION'): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
l=list(dict.fromkeys(walk(json.load(open(f)))))
for n in ns:
    p=D+f'img/isabel-{book}-{n}.jpg'
    if not os.path.exists(p):
        time.sleep(6)
        open(p,'wb').write(urllib.request.urlopen('https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':l[n]}),timeout=90).read())
    print(p)
