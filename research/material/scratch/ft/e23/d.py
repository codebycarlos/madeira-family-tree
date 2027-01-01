import json,sys,urllib.parse
exec(open('q.py').read().split('for w in')[0])
for i in sys.argv[1:]:
    d=get('/descriptions/'+i); print(i,json.dumps({k:v for k,v in d.items() if v and k not in('Files',)},ensure_ascii=False)[:3500])
