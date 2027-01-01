import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search'
def s(words,lo=None,hi=None,like=None,n=100,lvl='D'):
    f={'page':1,'perPage':n}
    if words: f['filter.*.ContainsAllWords']=words
    if lvl: f['filter.DescriptionLevel.In']=lvl
    if lo: f['filter.UnitDateInitial.GreaterThan']=lo
    if hi: f['filter.UnitDateInitial.LessThan']=hi
    if like: f['filter.CompleteUnitId.Like']=like
    time.sleep(6)
    j=json.load(urllib.request.urlopen(B+'?'+urllib.parse.urlencode(f),timeout=90))
    print('##',words,lo,hi,like,'total',j['Total'])
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',i.get('PhysLoc'),'img' if i.get('HasDigitalRepresentation') else '','|',(i.get('ScopeContent') or '')[:200].replace('\n',' '))
if __name__=='__main__':
    a=sys.argv[1:]; s(*[x if x!='-' else None for x in a])
