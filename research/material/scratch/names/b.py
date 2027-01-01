exec(open('n.py').read())
def words(n): return {w for w in sur(n).split() if w not in('de','da','do','dos','das','e')}
def g(i,s): return rank.get(P[i].get(s+'_grade'),0)
def chains(w):
    res=[]
    for i in A+['augusta-vieira-cha-cha']:
        if w not in words(P[i]['name']): continue
        def ext(x):
            out=[[x]]
            for s in('father','mother'):
                p=P[x].get(s)
                if p in P and w in words(P[p]['name']):
                    out.append([x]+ext(p))
            return max(out,key=len)
        res.append(ext(i))
    return max(res,key=len) if res else []
for w in ['Pita','Coelho','Vieira','Silva','Chá-chá','Chá-Chá','Castanho','Jardim','Ponte','Rodrigues','Loreto','Fernandes','Gouveia','Luz']:
    c=chains(w); print(w,len(c))
    for a,b_ in zip(c,c[1:]):
        s='father' if P[a].get('father')==b_ else 'mother'; print('   ',a,'<-',s,b_,P[a][s+'_grade'],P[a].get('parent_records'))
    n=[i for i in A if w in words(P[i]['name'])]; print('   carriers',len(n),sum(best[i]>=4 for i in n))
# surnames unlike either parent, proven both links
for i in A:
    d=P[i];f,m=d.get('father'),d.get('mother')
    if f in P and m in P and g(i,'father')>=4 and g(i,'mother')>=4 and words(d['name']) and not words(d['name'])&(words(P[f]['name'])|words(P[m]['name'])):
        print('NEITHER',d['name'],'|',P[f]['name'],'|',P[m]['name'],i,d.get('parent_records'))
# daughters devotional surnames
import collections as C
dev=['de Jesus','da Conceição','do Rosário','da Ascensão','das Neves','da Luz','da Trindade','dos Santos','da Encarnação','dos Anjos','da Ressurreição','de São João']
l=[i for i in A if any(P[i]['name'].endswith(x) for x in dev)]
print('dev',len(l),C.Counter(sex(i) for i in l),C.Counter((year(i)[0]-1)//100+1 for i in l))
for i in l: print('  ',P[i]['name'],i,best[i])
# same-first pairs proven counts
for s,x in(('father','M'),('mother','F')):
    pr=[(i,P[i][s]) for i in A if sex(i)==x and P[i].get(s) in P and g(i,s)>=4]
    print(s,sum(P[i]['name'].split()[0]==P[p]['name'].split()[0] for i,p in pr),len(pr))
# women by century transmission
for c in (17,18,19):
  for x in 'MF':
    T=C.Counter()
    for i in A:
        d=P[i];f,m=d.get('father'),d.get('mother'); y=year(i)[0]
        if sex(i)!=x or f not in P or m not in P or (y-1)//100+1!=c: continue
        w=words(d['name']);a=bool(w&words(P[f]['name']));b=bool(w&words(P[m]['name']))
        T['none' if not w else 'both' if a and b else 'f' if a else 'm' if b else 'neither']+=1
    print(c,x,dict(T))
n=[i for i in A if year(i)[1]]; print('dated by own marriage',len(n))
