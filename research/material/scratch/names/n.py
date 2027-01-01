import glob,re,collections as C,os
P={}
for f in glob.glob('/Users/carlossalazar/Code/familia-vieira/people/*.md'):
    t=open(f).read()
    if not t.startswith('---'): print('NOFM',f); continue
    h=t.split('---')[1]
    d=dict((k.strip(),v.strip()) for k,v in (l.split(':',1) for l in h.strip().split('\n') if ':' in l))
    d['_t']=t; P[d['id']]=d
rank={'Confirmed':5,'Proven':4,'Archive record':3,'Probable':2,'Possible':1}
# best route grade from Augusta (bottleneck)
best={'augusta-vieira-cha-cha':5}; todo=['augusta-vieira-cha-cha']; gen={'augusta-vieira-cha-cha':0}
while todo:
    i=todo.pop(0)
    for s in ('father','mother'):
        p=P[i].get(s)
        if p in P:
            g=min(best[i],rank.get(P[i].get(s+'_grade'),0))
            if g>best.get(p,-1) or p not in gen:
                best[p]=max(g,best.get(p,0)); gen.setdefault(p,gen[i]+1); todo.append(p)
kids=C.defaultdict(list)
for i,d in P.items():
    for s in ('father','mother'):
        if d.get(s) in P: kids[d[s]].append((i,s))
def year(i,seen=()):
    d=P[i]; m=re.match(r'(\d{4})',d.get('married',''))
    if m: return int(m[1]),True
    m=re.search(r'-(m|parent-m|grandparent-m)?(\d{4})$',i)
    if m:
        y=int(m[2]); k=m[1]
        return (y-(29 if k=='parent-m' else 58 if k=='grandparent-m' else 0 if k=='m' else -25)),False
    ys=[year(c,seen+(i,))[0] for c,_ in kids[i] if c not in seen]
    ys=[y for y in ys if y]
    return (min(ys)-29,False) if ys else (None,False)
def sex(i):
    s={x for _,x in kids[i]}
    if len(s)==1: return 'M' if 'father' in s else 'F'
    sp=P.get(P[i].get('spouse',''))
    if sp:
        s={x for _,x in kids[sp['id']]}
        if len(s)==1: return 'F' if 'father' in s else 'M'
    return '?'
A=[i for i in gen if i!='augusta-vieira-cha-cha']
def first(n):
    n=re.sub(r'^(Alferes|Capitão|Dona|D\.|Padre)\s+','',n); return n.split()[0]
def sur(n):
    n=re.sub(r'^(Alferes|Capitão|Dona|D\.|Padre)\s+','',n)
    n=re.sub(r'\(.*?\)','',n).strip()
    return ' '.join(n.split()[1:])
