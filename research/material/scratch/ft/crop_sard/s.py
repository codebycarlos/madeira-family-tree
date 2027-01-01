import json,subprocess,sys,urllib.parse
for w in sys.argv[1:]:
    q={'page':1,'perPage':60,'filter.*.ContainsAllWords':w,'filter.UnitDateInitial.LessThan':'1640-01-01'}
    r=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(q)],capture_output=True)
    try:d=json.loads(r.stdout)
    except Exception: print('ERR',w,r.stderr[-200:]);continue
    print('==',w,d['Total'],flush=True)
    for i in d['Items']:
        i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:200].replace('\n',' '),'|',i.get('PhysLoc'))
