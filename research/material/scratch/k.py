import sys,json
d=json.load(sys.stdin); print('Total',d.get('Total'),'returned',len(d.get('Items') or []))
for i in (d.get('Items') or [])[:int(sys.argv[1])]: print(i['ID'],i.get('Parent'),i.get('CompleteUnitId'),'|',i.get('UnitTitle'),'|',i.get('UnitDateInitial'),'|',(i.get('ScopeContent') or '')[:400].replace('\n',' / '),'| img',i.get('HasDigitalRepresentation'))
