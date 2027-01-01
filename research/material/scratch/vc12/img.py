import sys,json,time,urllib.parse,urllib.request
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u):
    time.sleep(3); return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'family-history-research'}),timeout=90).read()
def walk(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for i in sys.argv[1:]:
    ids=list(dict.fromkeys(walk(json.loads(get(f'{B}/descriptions/{i}/digitalobjects')))))
    print(i,len(ids))
    for k,v in enumerate(ids[:2],1):
        p=f'/private/tmp/claude-501/s/941281921152/scratchpad/vc12/img/{i}-{k}.jpg'
        open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v}))); print(p)
