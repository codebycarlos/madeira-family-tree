import sys,json,time,os,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
import fetch,hashlib
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u):
    if not os.path.exists(os.path.join(fetch.CACHE,hashlib.sha1(u.encode()).hexdigest())): time.sleep(2.2)
    return fetch.fetch(u)
def walk(o):
    if isinstance(o,dict):
        for v in o.values():
            if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper(): yield v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
def imgs(i):
    return list(dict.fromkeys(walk(json.loads(get(f'{B}/descriptions/{i}/digitalobjects')))))
def save(o,p): open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':o})))
if __name__=='__main__':
    for i in sys.argv[1:]:
        for k,v in enumerate(imgs(i)[:4],1):
            save(v,f'{i}-{k}.jpg'); print(f'{i}-{k}.jpg',v[-60:])
