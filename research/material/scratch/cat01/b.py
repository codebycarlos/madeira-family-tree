from list import *
t,out=search(**{'filter.CompleteUnitId.Like':'PT/ABM/PPTS01/003/*'})
def walk(o,L):
    if isinstance(o,dict):
        if o.get('DisseminationURL') and o.get('Name'): L.append(o['Name'])
        for v in o.values(): walk(v,L)
    elif isinstance(o,list):
        for v in o: walk(v,L)
res=[]
for i in out:
    if int(i['UnitDateInitial'][:4])<1860: continue
    r={'id':i['ID'],'y':i['UnitDateInitial'][:4],'ref':i['CompleteUnitId']}
    for k,u in (('d',''),('o','/digitalobjects')):
        time.sleep(2.2)
        j=json.loads(fetch(f"https://arquivo-abm.madeira.gov.pt/api/descriptions/{i['ID']}{u}"))
        if k=='d': r.update({x:j.get(x) for x in ('Dimensions','Note','ScopeContent','Arrangement','OtherFindAid','PhysTech')})
        else:
            L=[];walk(j,L);L=list(dict.fromkeys(L));r['n']=len(L);r['names']=L
    res.append(r);print(r['y'],r['id'],r['n'],r['Dimensions'],'|',r['Note'],'|',r['ScopeContent'],r['Arrangement'],r['OtherFindAid'],'|',r['names'][:2],r['names'][-2:],flush=True)
json.dump(res,open('deaths.json','w'))
