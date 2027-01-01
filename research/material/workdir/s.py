import sys,os,am
for w in sys.argv[1:]:
    d=am.search(**{'filter.*.ContainsAllWords':w,'filter.CompleteUnitId.Like':os.environ.get('P','PT/ABM/PPTS*')})
    print('==',w,d['Total'])
    for i in d['Items']:
        i=i.get('Item',i)
        r=i.get('CompleteUnitId') or ''
        print(i['ID'],r[7:],i.get('UnitDateInitial'),i.get('UnitTitle','').replace('Registo de ',''),'|',(i.get('ScopeContent') or '')[:150].replace('\n',' '),'|',i.get('PhysLoc'),'img' if i.get('HasDigitalRepresentation') else '')
