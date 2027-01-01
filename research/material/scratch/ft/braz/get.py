import json,sys,urllib.parse
sys.path.insert(0,'.')
from fetch import fetch
fs=sorted([f for o in json.load(open('do48721.json')) for f in (o.get('Files') or [])],key=lambda x:x['Name'])
if len(sys.argv)<2:
    print(len(fs)); [print(n,f['Name']) for n,f in enumerate(fs) if '12' in f['Name'][-9:] or n<3]
for n in map(int,sys.argv[1:]):
    p=f'braz/b48721-{n:04d}.jpg'
    open(p,'wb').write(fetch('https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']})))
    print(p,fs[n]['Name'])
