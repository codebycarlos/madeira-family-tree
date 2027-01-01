import json,sys,time,re,urllib.parse
sys.path.append('/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
def get(u): time.sleep(2.2); return fetch(u)
B='https://arquivo-abm.madeira.gov.pt/api'
for eid,name in (l.split(':') for l in sys.argv[1:]):
    d=json.loads(get(f'{B}/descriptions/{eid}')); d=d.get('Item',d); p=d['Parent']; pid=p['ID'] if isinstance(p,dict) else p
    s=json.dumps(json.loads(get(f'{B}/descriptions/{pid}/digitalobjects')))
    k=s.index(name+'.jpg')
    after=re.search(r'vault://DISSEMINATION/\w+',s[k:]); before=re.findall(r'vault://DISSEMINATION/\w+',s[:k])
    v=before[-1]
    if len(sys.argv)>0: print(name,'book',pid,s[k-200:k+600] if False else '')
    open(f'img/{name}.jpg','wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v})))
