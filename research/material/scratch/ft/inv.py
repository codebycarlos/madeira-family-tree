import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search'
for w in sys.argv[1:]:
    u=B+'?'+urllib.parse.urlencode({'page':1,'perPage':100,'filter.*.ContainsAllWords':w})
    try: j=json.load(urllib.request.urlopen(u,timeout=90))
    except Exception as e: print('ERR',w,e); time.sleep(6); continue
    print('==',w,j['Total'])
    for i in j['Items'][:100]:
        i=i.get('Item',i); r=i.get('CompleteUnitId') or ''
        if 'PPTS' in r or 'GCFUN' in r: continue
        print(i['ID'],r,i.get('UnitDateInitial'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:250].replace('\n',' '))
    time.sleep(6)
