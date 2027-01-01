import json,sys,urllib.parse
from fetch import fetch
def s(**f):
    d=json.loads(fetch('https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(dict(page=1,perPage=60,**f))))
    print('==',f,d['Total'])
    for i in d['Items']:
        i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),'|',(i.get('ScopeContent')or'')[:220].replace('\n',' '),i.get('HasDigitalRepresentation'))
for a in sys.argv[1:]:
    s(**{k:v for k,v in (x.split('=',1) for x in a.split(';'))})
