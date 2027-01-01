import json,subprocess,urllib.parse,sys
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search'
def s(w,ref='PT/ABM/*',lt='1650-01-01'):
    n=0;p=1
    while True:
        q={'page':p,'perPage':200,'filter.CompleteUnitId.Like':ref,'filter.UnitDateInitial.LessThan':lt}
        if w:q['filter.*.ContainsAllWords']=w
        r=subprocess.run(['./fetch.py',B+'?'+urllib.parse.urlencode(q)],capture_output=True)
        if r.returncode: print(w,r.stderr[-200:]);return
        j=json.loads(r.stdout)
        if p==1:print('##',w,ref,j['Total'])
        for i in j['Items']:
            i=i.get('Item',i);n+=1
            print(i['ID'],i.get('CompleteUnitId','')[7:],i.get('UnitDateInitial'),(i.get('UnitTitle')or'').replace('Registo de casamento: ','').strip()[:140],'|',(i.get('ScopeContent')or'')[:120].replace('\n',' '))
        if n>=j['Total'] or not j['Items'] or p>=4:return
        p+=1
for a in sys.argv[1:]:
    w,_,ref=a.partition('@'); w,_,lt=w.partition('<'); s(w,ref or 'PT/ABM/*',lt or '1650-01-01')
