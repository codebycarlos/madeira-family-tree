import json,sys,subprocess,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'
for a in sys.argv[1:]:
    f=dict(x.split('=',1) for x in a.split('&'))
    u=B+urllib.parse.urlencode(dict(page=1,perPage=200,**f))
    r=subprocess.run(['./fetch.py',u],capture_output=True)
    if r.returncode: print('ERR',r.stderr.decode()); continue
    j=json.loads(r.stdout); print('==',a,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('DescriptionLevel'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),'|',i.get('PhysLoc'),i.get('HasDigitalRepresentation'),(i.get('ScopeContent') or '')[:150].replace('\n',' '))
