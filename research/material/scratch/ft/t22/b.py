import sys,json,urllib.parse;sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'
r=json.loads(fetch(B+urllib.parse.urlencode({'page':1,'perPage':100,'filter.CompleteUnitId.Like':'PT/ABM/PPTS01/001'})))
print(r['Total'])
for i in r['Items']:
    s=i.get('_source') or i.get('Source') or i
    print(s.get('Id'),s.get('CompleteUnitId'),s.get('UnitTitle'),s.get('UnitDateInitial'),s.get('UnitDateFinal'),s.get('HasPublishedFiles'))
if r['Items']: print(list(r['Items'][0]))
