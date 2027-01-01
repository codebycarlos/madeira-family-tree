import sys,re,collections
sys.path.insert(0,'scripts'); import tree
P=tree.load()
P={k:v for k,v in P.items() if v.get('living') not in('yes','unknown')}
print(len(P),'people')
keys=collections.Counter(k for p in P.values() for k in p); print(keys)
# ancestors reachable
full=tree.load(); seen={};q=[('augusta-vieira-cha-cha',0,4)]
gens=collections.defaultdict(set)
while q:
    n,g,s=q.pop()
    gens[g].add(n)
    if (n,g) in seen: continue
    seen[(n,g)]=1
    for par,gr in tree.parents(full[n]): q.append((par,g+1,s))
uniq=set().union(*gens.values())
print('unique ancestors reachable',len(uniq)-1)
for g in sorted(gens): 
    slots=None
    print(g,len(gens[g]),2**g)
# pedigree collapse
paths=collections.Counter()
def walk(n):
    for par,_ in tree.parents(full[n]): paths[par]+=1; walk(par)
walk('augusta-vieira-cha-cha')
print('slots',sum(paths.values()),'unique',len(paths))
for n,c in paths.most_common(15): print(c,n)
for side in ('father','mother'):
  pass
