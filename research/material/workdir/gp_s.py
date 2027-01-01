import sys,json,subprocess,urllib.parse,os
def s(w,lo,hi,ref=None):
    q={'page':1,'perPage':50,'filter.*.ContainsAllWords':w,'filter.UnitDateInitial.GreaterThan':lo,'filter.UnitDateInitial.LessThan':hi}
    if ref:q['filter.CompleteUnitId.Like']=ref
    p=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(q)],capture_output=True,text=True)
    if p.returncode: print('ERR',w,p.stderr[-200:]);return
    j=json.loads(p.stdout);print('==',w,lo,hi,ref,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:400].replace('\r\n',' '),'|',i.get('PhysLoc'))
a=sys.argv[1:]
s(*[x or None for x in a])
