import json,time,subprocess,urllib.parse
FT='/private/tmp/claude-501/s/941281921152/scratchpad/ft/fetch.py'
B='https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?objectId='
for i,n in [(42941,'0054'),(42942,'0054'),(42943,'0076'),(5709,'0040'),(5991,'0030'),(42944,'0030'),(49079,'024v'),(49080,'025v'),(49060,'021v'),(49081,'021v'),(49075,'026v'),(49076,'029v')]:
    for r in json.load(open(f'../{i}.json')):
        for f in r['Files']:
            if f['Name']==n+'.jpg':
                time.sleep(2)
                subprocess.run(['python3','-I',FT,B+urllib.parse.quote(f['DisseminationURL'],safe=''),f"../img/{i}-{n}.jpg"])
