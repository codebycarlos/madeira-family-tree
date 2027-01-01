import json,time,subprocess,urllib.parse
FT='/private/tmp/claude-501/s/941281921152/scratchpad/ft/fetch.py'
B='https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?objectId='
for i in [42941,42942,42943,5709,5991,42944,49079,49080,49060,49081,49075,49076]:
    fs=sorted([f for r in json.load(open(f'../{i}.json')) for f in r['Files']],key=lambda f:f['Name'])
    names=[f['Name'] for f in fs]
    print(i,len(fs),names[:2],names[-6:])
    # last two images before the covers
    for f in fs[-4:-2]:
        time.sleep(2)
        r=subprocess.run(['python3','-I',FT,B+urllib.parse.quote(f['DisseminationURL'],safe=''),f"../img/{i}-{f['Name']}"])
