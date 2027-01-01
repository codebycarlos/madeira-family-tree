import sys,json,time
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
def walk(o,out):
    if isinstance(o,dict):
        s=[v for v in o.values() if isinstance(v,str) and v.startswith('vault://DISSEMINATION') and 'THUMB' not in v.upper()]
        if s: out.append((s[0],{k:v for k,v in o.items() if isinstance(v,(str,int)) and not str(v).startswith('vault')}))
        for v in o.values(): walk(v,out)
    elif isinstance(o,list):
        for v in o: walk(v,out)
for i in sys.argv[1:]:
    time.sleep(2); d=json.loads(fetch(f'{B}/descriptions/{i}'))
    par=d.get('Parent') or d.get('parent'); print(i,str(par)[:200])
    pid=par.get('Id') or par.get('id') if isinstance(par,dict) else par
    time.sleep(2); o=[];walk(json.loads(fetch(f'{B}/descriptions/{pid}/digitalobjects')),o)
    print(pid,len(o))
    for x in o[:3]+o[10:20]: print(x[0][-60:],str(x[1])[:200])
