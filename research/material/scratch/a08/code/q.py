import json,sys,hashlib,urllib.parse
exec(open('p.py').read().split('for i in')[0])
B='https://arquivo-abm.madeira.gov.pt/api'
for pid in sys.argv[1:]:
    o=[];walk(json.loads(fetch(f'{B}/descriptions/{pid}/digitalobjects')),o)
    for n,x in enumerate(o): print(n,x[1].get('FileName') or x[1].get('Name') or x[1].get('Title'),x[0][-8:])
