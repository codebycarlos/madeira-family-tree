import am
for s in ('001','002','004'):
    d=am.search(**{'filter.CompleteUnitId.Like':f'PT/ABM/PPTS03/{s}/*','filter.UnitDateInitial.LessThan':'1800-01-01','filter.DescriptionLevel.In':'F,UI,D,SR'})
    print('==',s,d['Total'])
    for i in d['Items'][:70]:
        i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),(i.get('UnitTitle') or '')[:80],i.get('PhysLoc'),i.get('HasDigitalRepresentation'))
