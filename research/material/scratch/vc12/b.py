import json,time,urllib.parse,urllib.request
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u):
    time.sleep(2.5); return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'family-history-research'}),timeout=90))
for i in (2433991,):
    d=get(f'{B}/descriptions/{i}')
    par=d.get('Parent') or d.get('ParentId')
    pid=par.get('ID') if isinstance(par,dict) else par
    print(i,pid)
    x=get(f'{B}/descriptions/{pid}/digitalobjects')
    f=sorted([a for o in x for a in (o.get('Files') or [])],key=lambda a:a['Name'])
    json.dump(f,open(f'/private/tmp/claude-501/s/941281921152/scratchpad/vc12/book{i}.json','w'))
    n=[a['Name'] for a in f]; print(len(n),n[:3],n[36:40])
