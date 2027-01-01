from list import *
for p in ['007','008','004','003']:
    t,out=search(**{'filter.CompleteUnitId.Like':f'PT/ABM/CRCPTS/{p}*'})
    out=[o for o in out if o.get('DescriptionLevel')!='D']
    print('== CRCPTS/'+p,t)
    for o in out:
        if (o.get('UnitDateInitial') or '')[:4]<='1926':
            print(o['ID'],o.get('CompleteUnitId'),o.get('UnitDateInitial'),o.get('UnitDateFinal'),o.get('DescriptionLevel'),o.get('HasDigitalRepresentation'),o.get('UnitTitle'))
t,out=search(**{'filter.CompleteUnitId.Like':'PT/ABM/CRCPTS*','filter.*.ContainsAllWords':'índice óbitos'})
print('index',t);show(t,out[:40])
j=json.loads(fetch('https://arquivo-abm.madeira.gov.pt/api/descriptions/2654444'));print({k:v for k,v in j.items() if isinstance(v,str) and len(v)>40})
