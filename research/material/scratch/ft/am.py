import json,sys,os,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u):
    L='img/.last'
    if os.path.exists(L): time.sleep(max(0,10.5-(time.time()-os.path.getmtime(L))))
    try: return urllib.request.urlopen(u,timeout=100).read()
    finally: open(L,'w').close()
def search(**f): return json.loads(get(B+'/descriptions/search?'+urllib.parse.urlencode(dict(page=1,perPage=100,**f))))
def files(b):
    j=f'img/book{b}.json'
    if not os.path.exists(j) or not os.path.getsize(j):
        x=get(f'{B}/descriptions/{b}/digitalobjects'); open(j,'wb').write(x)
    return sorted([x for o in json.load(open(j)) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
if __name__=='__main__':
    if sys.argv[1]=='s':
        for w in sys.argv[2:]:
            k,v=w.split('=',1); d=search(**{k:v}); print('==',w,d['Total'])
            for i in d['Items']:
                i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),i.get('PhysLoc'),i.get('HasDigitalRepresentation'),(i.get('ScopeContent') or '')[:200].replace('\n',' '))
    else:
        b=sys.argv[1]; f=files(b); print(len(f),'files',f[0]['Name'] if f else '')
        for n in map(int,sys.argv[2:]):
            p=f'img/b{b}-{n:04d}.jpg'
            if not (os.path.exists(p) and os.path.getsize(p)): open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f[n]['DisseminationURL']})))
            print(p,f[n]['Name'],flush=True)
