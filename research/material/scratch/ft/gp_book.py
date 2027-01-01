import sys,json,subprocess,urllib.parse,os
B='https://arquivo-abm.madeira.gov.pt/api'
par=sys.argv[1]; want=sys.argv[2:]
d=json.loads(subprocess.run(['./fetch.py',f'{B}/descriptions/{par}/digitalobjects'],capture_output=True,text=True).stdout or '[]')
L=[]
def walk(o):
    if isinstance(o,dict):
        if o.get('DisseminationURL') and o.get('Name'): L.append((o['Name'],o['DisseminationURL']))
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
if not want: print(par,len(L),[n for n,_ in L[:4]],[n for n,_ in L[-25:]])
for n,u in L:
    if any(n==w+'.jpg' or n.endswith('_'+w+'.jpg') for w in want):
        p=f'crop_g/B{par}-{n}'
        r=subprocess.run(['./fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':u}),p],capture_output=True,text=True); print(p,r.stderr[-100:])
