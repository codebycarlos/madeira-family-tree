import sys,json,time,os,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
sys.dont_write_bytecode=True
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'; T=os.path.dirname(os.path.abspath(__file__))
b=sys.argv[1]; a,z=int(sys.argv[2]),int(sys.argv[3])
d=json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects'))
def walk(o):
    if isinstance(o,dict):
        if 'DisseminationURL' in o: yield o['Name'],o['DisseminationURL']
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
m=dict(walk(d))
for n in range(a,z+1):
    p=f'{T}/{b}-{n:03}.jpg'
    if not os.path.exists(p):
        time.sleep(2)
        open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':m[f'{n:04}.jpg']})))
