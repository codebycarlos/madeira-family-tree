import json,sys,time,urllib.parse
sys.path.append('/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
for w in ('Vera Cruz',):
    u='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode({'page':1,'perPage':200,'filter.*.ContainsAllWords':w,'filter.DescriptionLevel.In':'D','filter.UnitDateInitial.GreaterThan':'1845-01-01','filter.UnitDateInitial.LessThan':'1912-01-01','filter.CompleteUnitId.Like':'PT/ABM/PPTS*/002*'})
    time.sleep(2.2);j=json.loads(fetch(u));print(j['Total'])
    for i in j['Items']:
        i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'))
