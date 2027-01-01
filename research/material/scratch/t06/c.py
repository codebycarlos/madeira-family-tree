import sys,json,urllib.parse,f
def desc(i):
    d=json.loads(f.get(f'{f.B}/descriptions/{i}'))
    print(i,d.get('CompleteUnitId'),d.get('DescriptionLevel'),d.get('UnitDateInitial'),d.get('UnitDateFinal'),d.get('UnitTitle'),d.get('PhysLoc'),d.get('Parent'),d.get('HasDigitalRepresentation'),(d.get('ScopeContent') or '')[:600])
    return d
def search(**q):
    u=f.B+'/descriptions/search?'+urllib.parse.urlencode(dict(q,page=1,perPage=100))
    j=json.loads(f.get(u));print(j['Total'])
    for i in j['Items']:
        i=i.get('Item',i);print(' ',i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),i.get('PhysLoc'))
