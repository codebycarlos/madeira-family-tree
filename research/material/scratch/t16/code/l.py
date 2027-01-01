import sys,json,time,subprocess
FT='/private/tmp/claude-501/s/941281921152/scratchpad/ft/fetch.py'
B='https://arquivo-abm.madeira.gov.pt/api'
for i in [42941,42942,42943,5709,5991,42944,49079,49080,49060,49081,49075,49076]:
    time.sleep(2)
    r=subprocess.run(['python3','-I',FT,f'{B}/descriptions/{i}/digitalobjects'],capture_output=True)
    open(f'../{i}.json','wb').write(r.stdout)
    try:
        d=json.loads(r.stdout); d=d if isinstance(d,list) else d.get('Items') or d.get('items') or d
        print(i,len(d),[x.get('Name') for x in d][:4],[x.get('Name') for x in d][-12:])
    except Exception as e: print(i,e,r.stderr[:200],r.stdout[:200])
