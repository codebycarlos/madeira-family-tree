import json,subprocess,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search'
w,lo,hi=sys.argv[1:4]
p={'page':1,'perPage':100,'filter.DescriptionLevel.In':'D','filter.*.ContainsAllWords':w,'filter.UnitDateInitial.LessThan':hi}
j=json.loads(subprocess.check_output(['./fetch.py',B+'?'+urllib.parse.urlencode(p)]))
print('##',w,j['Total'])
for i in j['Items']:
    i=i.get('Item',i)
    if (i.get('UnitDateInitial')or'')>=lo: print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),(i.get('UnitTitle')or'')[:120],'|',(i.get('ScopeContent')or'')[:200],'|',i.get('PhysLoc'))
