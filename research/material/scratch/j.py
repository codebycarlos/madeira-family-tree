import sys,json
try: d=json.load(sys.stdin)
except Exception as e: print('notjson',e); sys.exit()
print({k:v for k,v in d.items() if k!='Items' and not isinstance(v,(list,dict))} if isinstance(d,dict) else type(d))
for i in (d.get('Items') or [])[:3]: print({k:str(i.get(k))[:250] for k in ('ID','Parent','RootParent','CompleteUnitId','UnitTitle','UnitDateInitial','ScopeContent','HasDigitalRepresentation')})
