import json,sys,os,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api';S='/Users/carlossalazar/Code/familia-vieira/research/scans'
def get(u):
    time.sleep(2.1); return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'family-history-research'}),timeout=90).read()
def walk(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for i in ['5982','5978','42927','5985','42928']:
    ids=list(dict.fromkeys(walk(json.loads(get(f'{B}/descriptions/{i}/digitalobjects')))))
    json.dump(ids,open(f'{i}.json','w'));os.makedirs(i,exist_ok=True)
    for k,v in enumerate(ids,1):
        p=f'{i}/{k:04d}.jpg'
        if not os.path.exists(p): open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v})))
    print(i,len(ids),flush=True)
