import json,time,subprocess,urllib.parse,os
S='/private/tmp/claude-501/s/941281921152/scratchpad'
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u,o):
    time.sleep(2); r=subprocess.run(['python3','-I',S+'/ft/fetch.py',u,o],capture_output=True,text=True)
    if r.returncode: print('ERR',r.stderr[-200:])
def files(i):
    p=f'{S}/t17/{i}.json'
    if not os.path.exists(p): get(f'{B}/descriptions/{i}/digitalobjects',p)
    return sorted([f for r in json.load(open(p)) for f in r['Files']],key=lambda f:f['Name'])
def img(i,f): get(B+'/storage/storageobject?objectId='+urllib.parse.quote(f['DisseminationURL'],safe=''),f"{S}/t17/img/{i}-{f['Name']}")
