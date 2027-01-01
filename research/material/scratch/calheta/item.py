# item.py ID... : folio, then save the entry's own scans
import sys,json,urllib.parse
from s import get,B
from book import files
for i in sys.argv[1:]:
    d=json.loads(get(f'{B}/descriptions/{i}'));print(i,d['UnitTitle'],d.get('UnitDateInitial'),d.get('PhysLoc'),'parent',d.get('Parent'))
    for n,x in enumerate(files(i)[:3],1):
        p=f'i{i}-{n}.jpg';open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']})));print('  ',p,x['Name'])
