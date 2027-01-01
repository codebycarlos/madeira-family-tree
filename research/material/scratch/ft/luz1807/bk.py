"""bk.py BOOK N [N..]: nth image of a book, 1-based"""
import json,sys,subprocess,urllib.parse
H='/private/tmp/claude-501/s/941281921152/scratchpad/ft/'
B='https://arquivo-abm.madeira.gov.pt/api'
b=sys.argv[1]
r=subprocess.run([H+'fetch.py',f'{B}/descriptions/{b}/digitalobjects'],capture_output=True,check=True)
f=sorted([x for o in json.loads(r.stdout) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
print(b,len(f),f[0]['Name'],f[-1]['Name'])
for n in sys.argv[2:]:
    x=f[int(n)-1]; p=f'{H}luz1807/{b}-{int(n):04d}.jpg'
    subprocess.run([H+'fetch.py',B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']}),p],check=True); print(p,x['Name'])
