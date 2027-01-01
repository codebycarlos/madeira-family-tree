exec(open('n.py').read())
print('pages',len(P),'ancestors',len(A),'not reached',[i for i in P if i not in gen])
print('sex',C.Counter(sex(i) for i in A))
print('grade',C.Counter(best[i] for i in A))
print('odd names',[P[i]['name'] for i in A if re.search(r'[\(\?\[]| or |Unknown|unknown|^A |parent',P[i]['name'])])
cen=lambda i:(year(i)[0]-1)//100+1 if year(i)[0] else None
for c in [None,16,17,18,19,20]:
    g=[i for i in A if (cen(i) if year(i)[0] else None)==c]
    if not g: continue
    print('\nC',c,len(g),'proven+',sum(best[i]>=4 for i in g))
    for x in 'MF':
        l=[i for i in g if sex(i)==x]
        print(x,len(l),C.Counter(first(P[i]['name']) for i in l).most_common(8),'proven+:',C.Counter(first(P[i]['name']) for i in l if best[i]>=4).most_common(5))
    print('sur',C.Counter(sur(P[i]['name']) for i in g).most_common(12))
print('\nall first M',C.Counter(first(P[i]['name']) for i in A if sex(i)=='M').most_common(10))
print('all first F',C.Counter(first(P[i]['name']) for i in A if sex(i)=='F').most_common(10))
F=C.defaultdict(list)
for i in A:F[P[i]['name']].append(i)
for n,l in sorted(F.items(),key=lambda x:-len(x[1]))[:14]:
    print(n,len(l),[(i,best[i]) for i in l])
# surname transmission
def words(n): return {w for w in sur(n).split() if w not in('de','da','do','dos','das','e')}
for sx in 'MF':
  for lim in (0,4):
    T=C.Counter();n=0
    for i in A:
        d=P[i]
        if sex(i)!=sx: continue
        f,m=d.get('father'),d.get('mother')
        if f not in P or m not in P: continue
        if lim and (rank.get(d['father_grade'],0)<4 or rank.get(d['mother_grade'],0)<4):continue
        w=words(d['name']); n+=1
        if not w: T['no surname']+=1;continue
        a=bool(w&words(P[f]['name'])); b=bool(w&words(P[m]['name']))
        T['both' if a and b else 'father only' if a else 'mother only' if b else 'neither']+=1
    print('transmit',sx,'proven' if lim else 'all',n,dict(T))
# same name as parent / grandparent
for s,x in (('father','M'),('mother','F')):
    pairs=[(i,P[i][s]) for i in A if sex(i)==x and P[i].get(s) in P]
    same=[(i,p) for i,p in pairs if first(P[i]['name'])==first(P[p]['name'])]
    print(s,'same first',len(same),'of',len(pairs))
    for i,p in same: print('  ',P[i]['name'],i,p,P[i][s+'_grade'])
