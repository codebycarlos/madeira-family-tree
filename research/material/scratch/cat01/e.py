import urllib.parse
from list import *
def walk(o,L):
    if isinstance(o,dict):
        if o.get('DisseminationURL') and o.get('Name'): L.append(o['Name'])
        for v in o.values(): walk(v,L)
    elif isinstance(o,list):
        for v in o: walk(v,L)
def get(u):
    time.sleep(2.2); return json.loads(fetch('https://arquivo-abm.madeira.gov.pt/api/descriptions/'+u))
j=get('2710032');print({k:v for k,v in j.items() if k in('UnitTitle','ScopeContent','Note','Arrangement','Extents')})
for i in [63335,63289,63290,63291,63292,63293,63294,63295,63296,63297,63298,63299,63300,63301,63302]:
    d=get(str(i));L=[];walk(get(f'{i}/digitalobjects'),L);L=list(dict.fromkeys(L))
    print(d['UnitDateInitial'][:4],i,len(L),d.get('Dimensions'),'|',d.get('Note'),'|',d.get('ScopeContent'),'|',L[:3],L[-3:],[n for n in L if 'ind' in n.lower()],flush=True)
for p in ['001','002','003','004','005','006','007','009','010']:
    t,out=search(**{'filter.CompleteUnitId.Like':f'PT/ABM/CRCPTS/{p}','filter.*.ContainsAllWords':''}) if False else (None,[])
    time.sleep(2.2); j=json.loads(fetch(B+urllib.parse.urlencode({'page':1,'perPage':100,'filter.CompleteUnitId.Like':f'PT/ABM/CRCPTS/{p}'})))
    print(p,j['Total'],[(i.get('Item',i)['ID'],i.get('Item',i)['UnitTitle']) for i in j['Items'][:3]])
