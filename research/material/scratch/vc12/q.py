import sys,json,time,urllib.parse,urllib.request
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'
for spec in sys.argv[1:]:
    w,pref=spec.split('@')
    page=1
    while True:
        time.sleep(2.5)
        u=B+urllib.parse.urlencode({'page':page,'perPage':100,'filter.*.ContainsAllWords':w,'filter.CompleteUnitId.Like':pref})
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'family-history-research'}),timeout=90))
        if page==1: print('==',spec,d['Total'])
        for i in d['Items']:
            i=i.get('Item',i)
            y=str(i.get('UnitDateInitial'))
            if y[:4]<'1880' or y=='None':
                print(i['ID'],(i.get('CompleteUnitId') or '')[7:],y,(i.get('UnitTitle') or '').replace('Registo de ','')[:200],'|',(i.get('ScopeContent') or '')[:100].replace('\n',' '))
        if page*100>=d['Total'] or page>=8: break
        page+=1
