import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search'
for w in sys.argv[1:]:
    time.sleep(6)
    u=B+'?'+urllib.parse.urlencode({'page':1,'perPage':60,'filter.*.ContainsAllWords':w})
    try: j=json.load(urllib.request.urlopen(u,timeout=90))
    except Exception as e: print('ERR',w,e); continue
    print('==',w,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:350].replace('\n',' '))
