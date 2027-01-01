exec(open('q.py').read().split('for w in')[0])
import collections
c=collections.Counter()
for pg in (1,2):
    j=get('/descriptions/search',**{'page':pg,'perPage':100,'filter.CompleteUnitId.Like':'PT/ABM/CMPTS*'})
    for i in j['Items']:
        i=i.get('Item',i); c['/'.join(i['CompleteUnitId'].split('/')[2:4])]+=1
print(c)
