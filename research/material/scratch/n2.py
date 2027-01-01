import json
d=json.load(open('q.json')); print(' total',d.get('Total'))
for x in d.get('Items',[])[:12]:
    i=x.get('Item',x); print('  ',i['ID'],i['CompleteUnitId'],i['UnitTitle'][:120],i.get('UnitDateInitial'),i['DescriptionLevel'],i.get('HasPublishedFiles'))
