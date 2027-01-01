import re,pathlib,collections
P={}
for f in pathlib.Path('/Users/carlossalazar/Code/familia-vieira/people').glob('*.md'):
    t=f.read_text()
    if t.startswith('---'): P[f.stem]=dict(re.findall(r'^(\w+): *(.*)$',t.split('---')[1],re.M))
C={'Confirmed':0,'Proven':0,'Probable':1,'Possible':2}
S='augusta-vieira-cha-cha'
best={S:((0,0,0),[S])}
ch=True
import heapq
h=[((0,0,0),S,[S])];done={}
while h:
    c,i,p=heapq.heappop(h)
    if i in done: continue
    done[i]=(c,p)
    for k in('father','mother'):
        q=P[i].get(k)
        if q in P and q not in done:
            g=P[i][k+'_grade']; w=C[g]
            heapq.heappush(h,((c[0]+(w==2),c[1]+(w==1),c[2]+1),q,p+[q]))
        elif q and q not in P: print('dangling',i,k,q[:40]) if q!='none' else 0
print(len(P),len(done),'unreached',set(P)-set(done))
print(collections.Counter(c[:2] for c,p in done.values()))
par=collections.defaultdict(list)
for i,m in P.items():
    for k in('father','mother'):
        if m.get(k) in P: par[m[k]].append(i)
print('multi-child',sum(len(set(v))>1 for v in par.values()))
import functools
@functools.lru_cache(None)
def n(i): return 1 if i==S else sum(n(c) for c in par[i])
print('multi-path',sum(n(i)>1 for i in P),'max',max((n(i),i) for i in P))
print({k:P[S][k] for k in P[S] if 'grade' in k})
R=['Confirmed','Proven','Probable','Possible']
mm=collections.Counter()
for i,(c,p) in done.items():
    got=P[i]['weakest_link']; mine='Possible' if c[0] else 'Probable' if c[1] else 'Proven'
    mm[(got,mine)]+=1
print(mm)
sh=0
for i,(c,p) in done.items():
    pass
# parent_records empties on weak/strong
print(collections.Counter((max((m.get('father_grade'),m.get('mother_grade'))), bool(m['parent_records'].strip('[]"'))) for m in P.values()))
print(max((c[1],c[2],i) for i,(c,p) in done.items()))
