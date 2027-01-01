import json,sys,os,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api';S=os.path.dirname(os.path.abspath(__file__))
def get(u):
    time.sleep(2.1); return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"family-history-research"}),timeout=90).read()
def ls(b):
    p=f'{S}/{b}.json'
    if not os.path.exists(p): open(p,'wb').write(get(f'{B}/descriptions/{b}/digitalobjects'))
    o=[];
    def walk(x):
        if isinstance(x,dict):
            if 'DisseminationURL' in x: o.append((x.get('Name'),x['DisseminationURL']))
            for v in x.values(): walk(v)
        elif isinstance(x,list):
            for v in x: walk(v)
    walk(json.load(open(p)))
    return sorted(set(o))
def page(b,i):
    l=ls(b); p=f'{S}/{b}-{i:03}.jpg'
    if not os.path.exists(p): open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':l[i][1]})))
    return p
if __name__=='__main__':
    b=sys.argv[1]; l=ls(b)
    if len(sys.argv)==2: print(len(l),[n for n,_ in l])
    else:
        for i in map(int,sys.argv[2:]): print(page(b,i))
