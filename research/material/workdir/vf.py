import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def g(u): time.sleep(6); return urllib.request.urlopen(u,timeout=90).read()
for e in sys.argv[1:]:
    p=json.loads(g(f'{B}/descriptions/{e}'))['Parent']
    d=json.loads(g(f'{B}/descriptions/{p}/digitalobjects'))
    json.dump(d,open(f'img/vf-{e}.json','w'))
    n=[x['Name'] for o in d for x in o['Files']]
    print(e,p,len(n),n[:14],n[36:42],n[70:80])
