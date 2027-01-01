import json,sys,urllib.parse
sys.path.insert(0,'.')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
def s(words,lo,hi):
    d=json.loads(fetch(B+'/descriptions/search?'+urllib.parse.urlencode({'page':1,'perPage':100,'filter.*.ContainsAllWords':words,'filter.UnitDateInitial.GreaterThan':lo,'filter.UnitDateInitial.LessThan':hi})))
    print('##',words,lo,hi,d['Total'])
    for i in d['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:200].replace('\n',' '))
s('José Silva Gaspar casamento','1800','1832')
s('José Silva Gaspar','1836-07','1860')
for e in ('600538','600089','600567','159218'):
    fs=[x for o in json.loads(fetch(f'{B}/descriptions/{e}/digitalobjects')) for x in (o.get('Files') or [])]
    for n,x in enumerate(fs[:2]):
        p=f'g2/e{e}-{n+1}.jpg'; open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']}))); print(p,x['Name'])
