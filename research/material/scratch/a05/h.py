exec(open('g.py').read().split('import collections')[0])
import collections
c=collections.Counter()
for i in A.values(): c['/'.join((i.get('CompleteUnitId') or '').split('/')[:4])]+=1
print(c.most_common(15))
for f in ['test','part']:
    print('==',f)
    for i in json.load(open(f+'.json')): print(i['ID'],i.get('CompleteUnitId'),str(i.get('UnitDateInitial'))[:4],(i.get('UnitTitle') or '')[:90])
court=[i for i in json.load(open('court.json')) if 'TJCPTS' in i.get('CompleteUnitId','')]
ys=sorted(str(i.get('UnitDateInitial'))[:4] for i in court); print(len(court),ys[:20])
for i in court:
    if str(i.get('UnitDateInitial'))[:4]<'1870': print(i['ID'],str(i.get('UnitDateInitial'))[:4],i.get('UnitTitle'))
