import json
d=json.load(open('q.json')); print(' total',d['Total']); print(' facets',json.dumps(d['FacetsFields'],ensure_ascii=False)[:500])
for x in d['Items'][:12]:
    i=x.get('Item',x); print('  ',i['ID'],i['CompleteUnitId'],i['UnitTitle'][:130],i.get('UnitDateInitial'),i.get('UnitDateFinal'),i['DescriptionLevel'],i.get('HasPublishedFiles'))
