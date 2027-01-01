import json,urllib.request,time
def walk(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+'/'+k)
    elif isinstance(o,list):
        for x in o[:3]: yield from walk(x,p+'[]')
    elif isinstance(o,str) and ('/' in o or '.jpg' in o.lower()): yield p,o
for i in (159385,42511,42120):
    try: d=json.load(open(f'do_{i}.json'))
    except Exception as e: print(i,e); continue
    for p,v in list(walk(d))[:12]: print(i,p,v[:250])
