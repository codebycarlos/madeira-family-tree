import json,sys,time,urllib.parse
exec(open('p.py').read().split('for i in')[0])
B='https://arquivo-abm.madeira.gov.pt/api'
D='/private/tmp/claude-501/s/941281921152/scratchpad/a08/img'
def book(e):
    d=json.loads(fetch(f'{B}/descriptions/{e}'));p=d.get('Parent') or d.get('parent')
    return p.get('Id') or p.get('id') if isinstance(p,dict) else p
# args: entryid:suffix
for a in sys.argv[1:]:
    e,suf=a.split(':'); time.sleep(2); pid=book(e); o=[];time.sleep(2);walk(json.loads(fetch(f'{B}/descriptions/{pid}/digitalobjects')),o)
    hit=[x for x in o if str(x[1].get('FileName') or x[1].get('Name') or x[1].get('Title')).endswith('_'+suf+'.jpg')]
    print(e,pid,len(o),len(hit))
    if hit:
        time.sleep(2);p=f'{D}/{e}_{suf}.jpg';open(p,'wb').write(fetch(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':hit[0][0]})));print(p)
