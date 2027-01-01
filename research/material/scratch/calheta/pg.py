# pg.py BOOK folio... : save pages whose name ends _folio.jpg
import sys,urllib.parse
from s import get,B
from book import files
b=sys.argv[1]
for x in files(b):
    e=x['Name'].split('_',1)[1][:-4]
    if e in sys.argv[2:]:
        p=f'b{b}_{e}.jpg';open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']})));print(p)
