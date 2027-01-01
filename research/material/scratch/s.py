import sys,json,urllib.parse;sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad')
from a import *
allr={}
Q=["Manuel Vieira Júnior Augusta Pita","Fernandes de Jesus Francisco Vera Cruz","Teixeira Vera Cruz Eugénia","Antónia Vera Cruz óbito Canhas","Coelho da Vera Cruz registo de óbito","Antónia Francisco Coelho da Vera Cruz 1896"]
for q in Q:
    p=1
    while True:
        u=B+'/descriptions/search?'+urllib.parse.urlencode({'page':p,'perPage':200,'filter.*.ContainsAllWords':q})
        try: j=json.loads(get(u))
        except Exception as e: print(q,e);break
        it=[i.get('Item',i) for i in j['Items']]
        print(q,'| total',j['Total'],flush=True)
        for i in it: allr[i['ID']]=i
        if not it or p*200>=j['Total'] or p>=4: break
        p+=1
json.dump(allr,open('/private/tmp/claude-501/s/941281921152/scratchpad/r2.json','w'),ensure_ascii=False)
