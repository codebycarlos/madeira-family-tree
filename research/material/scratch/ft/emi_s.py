import subprocess,json,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search'
def s(n=25,**f):
    q=dict(page=1,perPage=n); q.update({k.replace('__','.').replace('ALL','*'):v for k,v in f.items()})
    p=subprocess.run(['./fetch.py',B+'?'+urllib.parse.urlencode(q)],capture_output=True)
    if p.returncode: print('ERR',p.stderr.decode()[-200:]); return
    j=json.loads(p.stdout); print('##',f,'total',j['Total'])
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),(i.get('UnitDateInitial')or'')[:10],i.get('UnitTitle'),'|',(i.get('ScopeContent')or'')[:330].replace('\n',' '))
P={'filter__CompleteUnitId__Like':'PT/ABM/GCFUN/003*'}
