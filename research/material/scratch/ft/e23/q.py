import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def get(p,**q):
    time.sleep(2.5); return json.load(urllib.request.urlopen(B+p+('?'+urllib.parse.urlencode(q) if q else ''),timeout=90))
for w in sys.argv[1:]:
    j=get('/descriptions/search',**{'page':1,'perPage':100,'filter.*.ContainsAllWords':w})
    print('##',w,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('DescriptionLevel'),i.get('CompleteUnitId'),(i.get('UnitDateInitial')or'')[:4],(i.get('UnitDateFinal')or'')[:4],i.get('UnitTitle'),i.get('HasDigitalRepresentation'),'|',(i.get('ScopeContent')or'')[:120].replace('\n',' '))
