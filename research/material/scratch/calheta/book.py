# book.py BOOK [n ...] : list files of a book / save the nth files
import sys,json,urllib.parse
from s import get,B
def files(b):
    j=json.loads(get(f'{B}/descriptions/{b}/digitalobjects'))
    return sorted([x for o in j for x in (o.get('Files') or [])],key=lambda x:x['Name'])
if __name__=='__main__':
    b=sys.argv[1];f=files(b);print(len(f),[x['Name'] for x in f[:3]+f[-2:]])
    for n in map(int,sys.argv[2:]):
        p=f'b{b}-{n:04d}.jpg';open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']})));print(p,f[n]['Name'])
