import json,subprocess,sys,os,urllib.parse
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
    j=f'crop_sard/{i}.json'; f(f'{B}/descriptions/{i}/digitalobjects',j)
    for k,v in enumerate(list(dict.fromkeys(walk(json.load(open(j)))))[:4],1):
        p=f'crop_sard/{i}-{k}.jpg'; f(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v}),p); print(p,v)
