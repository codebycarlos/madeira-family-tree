import json,subprocess,sys,urllib.parse
lt=sys.argv[1]
for w in sys.argv[2:]:
    r=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode({"page":1,"perPage":200,"filter.UnitTitle.ContainsAllWords":w,"filter.UnitDateInitial.LessThan":lt+"-01-01"})],capture_output=True)
    if r.returncode: print(w,r.stderr.decode()); continue
    d=json.loads(r.stdout);print('==',w,d['Total'])
    for i in d['Items'][:40]:
        i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',i.get('PhysLoc'),'|',(i.get('ScopeContent') or '')[:200].replace('\n',' '))
