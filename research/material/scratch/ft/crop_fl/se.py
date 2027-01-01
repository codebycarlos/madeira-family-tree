import json,subprocess,sys,urllib.parse
a=dict(x.split('=',1) for x in sys.argv[1:])
q=dict(page=1,perPage=100);q.update({('filter.'+k):v for k,v in a.items()})
r=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(q)],capture_output=True)
if r.returncode: sys.exit(r.stderr.decode()[-300:])
d=json.loads(r.stdout);print('==',a,d['Total'])
for i in d['Items']:
  i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),(i.get('UnitTitle') or '')[:120],'|',(i.get('ScopeContent') or '')[:350].replace('\n',' '),i.get('PhysLoc'),i.get('HasDigitalRepresentation'))
