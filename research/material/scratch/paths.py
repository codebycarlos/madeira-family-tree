import re,glob,os,functools
P={}
for f in glob.glob('people/*.md'):
    t=open(f).read(); fm=t.split('---')[1] if t.startswith('---') else ''
    d=dict(re.findall(r'(?m)^(\w+): (.*)$',fm)); d['body']=t
    if 'id' in d: P[d['id']]=d
root=[i for i,d in P.items() if d.get('name','').startswith('Augusta Vieira')]
print('root',root)
solid={'Confirmed','Proven','Archive record'}
def walk(ok):
    best={root[0]:[root[0]]}; q=[root[0]]
    for i in q:
        for k in ('father','mother'):
            p=P[i].get(k)
            if p in P and P[i].get(k+'_grade') in ok and p not in best:
                best[p]=best[i]+[p]; q.append(p)
    return best
for label,ok in (('SOLID',solid),('PROBABLE',solid|{'Probable'})):
    b=walk(ok)
    y=sorted((int(P[i]['married'][:4]),i) for i in b if P[i].get('married','')[:4].isdigit())[:8]
    print(label)
    for yr,i in y: print(yr,P[i]['name'],P[i].get('marriage_grade'),P[i].get('marriage_record'),'| '+' > '.join(P[x]['name'] for x in b[i]))
c=[i for i,d in P.items() if d.get('marriage_record','').startswith('167982')]
print('1819',c,[P[i]['name'] for i in c])
def anc(i,s):
    for k in ('father','mother'):
        p=P[i].get(k)
        if p in P and p not in s: s.add(p); anc(p,s)
    return s
for i in c:
    a=anc(i,set()); ys=[int(P[x]['married'][:4]) for x in a if P[x].get('married','')[:4].isdigit()]
    print(P[i]['name'],'ancestors',len(a),'oldest',min(ys or [0]))
for i in c: print(P[i]['body'])
