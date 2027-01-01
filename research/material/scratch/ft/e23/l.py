exec(open('q.py').read().split('for w in')[0])
import sys
for p in sys.argv[1:]:
    j=get('/descriptions/search',**{'page':1,'perPage':20,'filter.CompleteUnitId.Like':p})
    print(p,j['Total'],[(i.get('Item',i)['ID'],i.get('Item',i).get('CompleteUnitId'),i.get('Item',i).get('UnitTitle')) for i in j['Items']])
