import os,re,collections
c=collections.Counter();g=collections.defaultdict(list)
for f in sorted(os.listdir('people')):
    t=open('people/'+f).read()
    if not t.startswith('---'): print('skip',f); continue
    h=dict(l.split(': ',1) for l in t.split('---\n')[1].splitlines() if ': ' in l)
    for k in('father_grade','mother_grade','marriage_grade','weakest_link'):
        if k in h:c[k,h[k]]+=1
    p=[k[0:2] for k in('father_grade','mother_grade','marriage_grade') if h.get(k)=='Probable']
    if p:g[h.get('reports')].append((f[:-3],'/'.join(p),h.get('married'),h['father'],h['mother'],h['parent_records'],h.get('marriage_record')))
for k,v in sorted(c.items()):print(k,v)
print(sum(map(len,g.values())))
for r,v in g.items():
    print('##',r,len(v))
    for x in v:print('  ',*x)
