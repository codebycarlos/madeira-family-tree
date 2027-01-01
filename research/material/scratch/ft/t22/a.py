import sys,json;sys.path.insert(0,'..' if False else '/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
d=lambda p: json.loads(fetch(B+p))
x=d('/descriptions/42493');print(x['UnitTitle'],x['Parent'])
s=x['Parent']
for path in (f'/descriptions/{s}/children',):
    try:
        c=d(path);print(json.dumps(c)[:6000])
    except SystemExit as e: print(e)
