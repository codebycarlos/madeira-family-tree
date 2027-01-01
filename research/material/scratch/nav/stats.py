import re,pathlib,collections,unicodedata,json
P={}
C=collections.Counter()
for f in pathlib.Path('people').glob('*.md'):
    t=f.read_text()
    if t.startswith('---'):
        m=dict(re.findall(r'^(\w+): *(.*)$',t.split('---')[1],re.M)); P[f.stem]=m
        for k,v in m.items():
            if v.strip(' "'): C[k]+=1
print(len(P),C)
pl=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().strip('"')
N=collections.Counter(pl(m.get('name','')) for m in P.values())
d={k:v for k,v in N.items() if v>1}
print('dup names',len(d),'people',sum(d.values()),N.most_common(8))
Y=lambda m:next((re.search(r'\b1[4-9]\d\d\b',m.get(k,'')).group() for k in('born','baptised','married') if re.search(r'\b1[4-9]\d\d\b',m.get(k,''))),'')
print('no year',sum(not Y(m) for m in P.values()))
print('dup people no year',sum(1 for m in P.values() if N[pl(m.get('name',''))]>1 and not Y(m)))
c=collections.Counter((pl(m.get('name','')),Y(m)) for m in P.values()); print('name+year still clash',sum(v for v in c.values() if v>1))
kids=collections.defaultdict(list)
for i,m in P.items():
    for k in('father','mother'):
        if m.get(k) in P: kids[m[k]].append(i)
c=collections.Counter((pl(m.get('name','')),Y(m),tuple(sorted(kids[i]))) for i,m in P.items());print('name+year+child clash',sum(v for v in c.values() if v>1))
c=collections.Counter((pl(m.get('name','')),Y(m)) for m in P.values())
for i,m in P.items():
    if m.get('name','').strip('"')in('Maria da Silva','Manuel da Silva','Manuel Rodrigues') : print(i,Y(m),[P[k]['name'] for k in kids[i]])
print('long names >34',sum(len(m.get('name','').strip('"'))>34 for m in P.values()))
sn=collections.Counter(pl(m.get('name','')).split()[-1] for m in P.values() if m.get('name'));print(len(sn),sn.most_common(20))
print('multi child',sum(len(v)>1 for v in kids.values()))
print('places sample',[re.sub(r'\d{5,}','#',m.get(k,'')) [:90] for m in list(P.values())[:6] for k in m if 'place' in k or k in('born','baptised','married')])
print('---')
def ey(i,d=0):
    m=P[i]; y=Y(m)
    if y: return int(y)
    r=[e for e in (ey(k,d+1) for k in kids[i]) if e]
    return min(r)-28 if r else None
print('no estimate via child',sum(ey(i) is None for i in P))
print('child has place, own missing',sum(1 for i,m in P.items() if not m.get('marriage_place') and any(P[k].get('marriage_place') for k in kids[i])),'no place',sum(1 for m in P.values() if not m.get('marriage_place')))
print(collections.Counter(m.get('marriage_place') for m in P.values()).most_common(15))
pc=collections.Counter((pl(m['name']),Y(m),m.get('marriage_place')) for m in P.values());print('name+year+place clash',sum(v for v in pc.values() if v>1))
for s in('vieira','rodrigues','silva'):print(s,sum(s in pl(m['name']) .split() for m in P.values()))
