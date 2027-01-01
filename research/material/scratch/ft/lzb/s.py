import json,subprocess,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
f=dict(a.split('=',1) for a in sys.argv[1:])
p=1
while 1:
    r=subprocess.run(['./fetch.py',B+'/descriptions/search?'+urllib.parse.urlencode(dict(page=p,perPage=200,**f))],capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode())
    j=json.loads(r.stdout)
    if p==1: print(j['Total'])
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:200].replace('\n',' '),'|',i.get('PhysLoc'),i.get('HasDigitalRepresentation'))
    if p*200>=j['Total'] or p>=5: break
    p+=1
