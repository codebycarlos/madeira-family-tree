import json,sys,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
for w in sys.argv[1:]:
    f=dict(p.split('=',1) for p in w.split(';'))
    d=json.loads(fetch('https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(dict(page=1,perPage=50,**f))))
    print('==',w,d['Total'])
    for i in d['Items'][:50]:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),i.get('PhysLoc'),i.get('HasDigitalRepresentation'),'|',(i.get('ScopeContent') or '')[:350].replace('\n',' '))
