import subprocess,json,sys,urllib.parse
for w in sys.argv[2:]:
    u='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode({'page':1,'perPage':60,'filter.*.ContainsAllWords':w,'filter.CompleteUnitId.Like':sys.argv[1],'filter.UnitDateInitial.LessThan':'1660-01-01'})
    d=json.loads(subprocess.run(['./fetch.py',u],capture_output=True).stdout or '{"Total":"ERR","Items":[]}')
    print('==',w,d['Total'],flush=True)
    for i in d['Items']:
        i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),(i.get('ScopeContent') or '')[:150].replace('\n',' '))
