import json,sys,urllib.parse
exec(open('q.py').read().split('for w in')[0])
for p in sys.argv[1:]:
    j=get('/descriptions/search',**{'page':1,'perPage':100,'filter.CompleteUnitId.Like':p,'filter.DescriptionLevel.In':'SR,SSR,SC,SSC,UI'})
    print('##',p,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('DescriptionLevel'),i.get('CompleteUnitId'),(i.get('UnitDateInitial')or'')[:4],(i.get('UnitDateFinal')or'')[:4],i.get('UnitTitle'))
