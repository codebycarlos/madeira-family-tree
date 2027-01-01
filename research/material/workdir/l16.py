import json,subprocess,sys,urllib.parse
seen=set()
for w in sys.argv[1:]:
    q={'page':1,'perPage':50,'filter.*.ContainsAllWords':w,'filter.UnitDateInitial.LessThan':'1640-01-01'}
    p=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(q)],capture_output=True,text=True)
    if p.returncode: print('ERR',w,p.stderr[-200:]);continue
    j=json.loads(p.stdout);print('==',w,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i)
        if i['ID'] in seen: continue
        seen.add(i['ID']);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:250].replace('\r\n',' '),'|',i.get('PhysLoc'),i.get('HasDigitalRepresentation'))
