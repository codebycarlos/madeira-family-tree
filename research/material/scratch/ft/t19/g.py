import json,sys,time,urllib.parse,os
sys.path.insert(0,'..')
from fetch import fetch
def files(y): return {f['Name']:f for r in json.load(open(f'{y}.json')) for f in r['Files']}
def get(y,n):
    o=f'{y}_{n}'
    if not os.path.exists(o):
        time.sleep(2)
        open(o,'wb').write(fetch('https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?objectId='+urllib.parse.quote(files(y)[n]['DisseminationURL'],safe='')))
    print(o)
if __name__=='__main__':
    for a in sys.argv[1:]:
        y,n=a.split(':'); get(int(y),n)
