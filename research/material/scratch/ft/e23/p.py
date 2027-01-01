import json,sys,urllib.parse,collections
exec(open('q.py').read().split('for w in')[0])
for w in sys.argv[1:]:
    allr=[];pg=1
    while True:
        j=get('/descriptions/search',**{'page':pg,'perPage':100,'filter.*.ContainsAllWords':w})
        allr+=[i.get('Item',i) for i in j['Items']]
        if pg*100>=j['Total'] or pg>=4: break
        pg+=1
    print('##',w,j['Total'],collections.Counter('/'.join((i.get('CompleteUnitId')or'').split('/')[:3]) for i in allr))
    for i in allr:
        r=i.get('CompleteUnitId')or''
        t=(i.get('UnitTitle')or'')+' '+(i.get('ScopeContent')or'')
        if ('Ponta do Sol' in t or 'CMPTS' in r or 'ACPTS' in r or 'Canhas' in t) and not any(x in r for x in ('PPTS','CRC','GCFUN/003','/CFF/')):
            print(i['ID'],r,(i.get('UnitDateInitial')or'')[:4],(i.get('UnitDateFinal')or'')[:4],i.get('UnitTitle'),i.get('HasDigitalRepresentation'))
