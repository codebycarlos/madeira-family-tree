import json,time,urllib.request,urllib.parse
exec(open(__file__.replace('av3','av')).read().split("S='STAR")[0])
A='https://arquivo-abm.madeira.gov.pt/api/descriptions/'
for i in (670090,1035216,2676207):
    time.sleep(1.5); j=json.load(urllib.request.urlopen(A+str(i),timeout=90)); j=j.get('Item',j)
    print(i,{k:(str(v)[:700]) for k,v in j.items() if v and k in('CompleteUnitId','UnitTitle','UnitDateInitial','UnitDateFinal','ScopeContent','AccessRestrict','AccessConditions','PhysLoc','Parent','OtherFindAid','HasDigitalRepresentation','Note')}); print(list(j)[:60])
q(CompleteUnitId__Like='PT/ABM/GCFUN/002*',UnitDateInitial__GreaterThan='1955')
q(CompleteUnitId__Like='PT/ABM/GCFUN/003*',UnitDateInitial__GreaterThan='1955')
q(CompleteUnitId__Like='PT/ABM/CRCPTS/001*',UnitDateInitial__GreaterThan='1920-01-01',DescriptionLevel__In='UI')
q(UnitTitle__ContainsAllWords='recenseamento militar',CompleteUnitId__Like='PT/ABM/CMPTS*')
q(STAR__ContainsAllWords='Distrito de Recrutamento Funchal')
