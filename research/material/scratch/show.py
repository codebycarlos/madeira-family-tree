import json,sys
d=json.load(open('r.json')); d=d.get('Item',d)
for k in ['ID','CompleteUnitId','UnitTitle','UnitDateInitial','UnitDateFinal','ScopeContent','PhysLoc','HasDigitalRepresentation','HasPublishedFiles','Parent','AccessRestrict','UseRestrict','OtherFindAid']: 
    if d.get(k): print(' ',k,':',str(d[k])[:600])
