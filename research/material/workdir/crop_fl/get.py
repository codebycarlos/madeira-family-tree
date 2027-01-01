import json,subprocess,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def f(u,o): subprocess.run(['./fetch.py',u,o],check=True)
def walk(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for i in sys.argv[1:]:
    j=f'crop_fl/{i}.json'; f(f'{B}/descriptions/{i}/digitalobjects',j)
    ids=list(dict.fromkeys(walk(json.load(open(j)))))
    print(i,len(ids))
    for k,v in enumerate(ids[:3],1):
        f(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v}),f'crop_fl/{i}-{k}.jpg'); print(f'crop_fl/{i}-{k}.jpg')
