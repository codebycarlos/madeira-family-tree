import re,pathlib,collections,json
R=pathlib.Path('/Users/carlossalazar/Code/familia-vieira/people')
T={p.stem:p.read_text() for p in R.glob('*.md') if p.stem!='carlos-vieira'}
M={k:dict(re.findall(r"^(\w+): *(.*)$",t.split('---')[1],re.M)) for k,t in T.items()}
S={"Confirmed":4,"Proven":4,"Archive record":3,"Probable":2,"Possible":1}
START='augusta-vieira-cha-cha'
def par(p,mn):
    for r in('father','mother'):
        x=M[p].get(r)
        if x in M and S.get(M[p].get(r+'_grade'),0)>=mn: yield x
for mn,l in((1,'all grades'),(2,'>=Probable'),(3,'solid')):
    paths=collections.defaultdict(collections.Counter)  # person->gen->nbr
    paths[START][0]=1
    order=[];seen=set()
    def dfs(p):
        if p in seen:return
        seen.add(p)
        for q in par(p,mn):dfs(q)
        order.append(p)
    dfs(START)
    for p in reversed(order):
        for q in par(p,mn):
            for g,n in paths[p].items(): paths[q][g+1]+=n
    slots=sum(sum(c.values()) for c in paths.values())-1
    d=len(order)-1
    multi={p:dict(paths[p]) for p in order if sum(paths[p].values())>1}
    print('=====',l,'distinct ancestors',d,'slots',slots,'repeated',len(multi))
    maxg=max(g for c in paths.values() for g in c)
    for g in range(1,maxg+1):
        ps=[p for p in order if g in paths[p]]
        print(' gen',g,'slots filled',sum(paths[p][g] for p in ps),'/',2**g,'distinct',len(ps))
    # top repeated: those whose children are not all repeated same amount
    top=[p for p in multi if any(sum(paths[c].values())<sum(paths[p].values()) for c in order if p in list(par(c,mn))) ]
    for p in top:
        kids=[c for c in order if p in list(par(c,mn))]
        print('  REP',p,multi[p],'children:',[(c,M[c].get('father_grade') if M[c].get('father')==p else M[c].get('mother_grade')) for c in kids])

print("#### COUPLES")
import functools
def anc(p,mn):
    out={p:(0,4)}
    q=[p]
    while q:
        c=q.pop(0)
        for r in('father','mother'):
            x=M[c].get(r); g=S.get(M[c].get(r+'_grade'),0)
            if x in M and g>=mn:
                d,w=out[c][0]+1,min(out[c][1],g)
                if x not in out: out[x]=(d,w);q.append(x)
    return out
L={4:'Proven',3:'ArchiveRec',2:'Probable',1:'Possible'}
couples={}
for c in M:
    f,m=M[c].get('father'),M[c].get('mother')
    if f in M and m in M: couples.setdefault((f,m),[]).append(c)
A=anc(START,1)
rel=[]
for (f,m),kids in couples.items():
    if f not in A: continue
    a,b=anc(f,1),anc(m,1)
    com=set(a)&set(b)
    # most recent common
    top=[x for x in com if not any(y!=x and x in anc(y,1) for y in com)]
    if top:
        rel.append((M[f].get('married','?'),f,m,[(x,a[x][0],b[x][0],L[min(a[x][1],b[x][1])]) for x in top], M[f].get('marriage_grade')))
for r in sorted(rel): print(r)
print('couples',len([1 for f,m in couples if f in A]))
# by century, place
ms={}
for p,d in M.items():
    if p in A and d.get('spouse') and d.get('married'):
        k=frozenset([p,d['spouse']]); ms[k]=(d['married'][:4],d.get('marriage_place'),d.get('marriage_grade'))
t=collections.Counter((v[0][:2]+'00',v[1]) for v in ms.values());print('marriages',len(ms));print(sorted(t.items(),key=str))
print(collections.Counter(v[1] for v in ms.values()))
print(collections.Counter(v[2] for v in ms.values()))
for k,v in ms.items():
    if v[1] not in('Canhas','Ponta do Sol'): print(v,sorted(k))
