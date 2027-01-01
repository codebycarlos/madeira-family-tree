import os,re,sqlite3,collections,datetime as D
R='/Users/carlossalazar/Code/familia-vieira/'
P={}
for f in os.listdir(R+'people'):
    t=open(R+'people/'+f).read()
    if t.startswith('---'): P[f[:-3]]=(dict(l.split(': ',1) for l in t.split('---\n')[1].splitlines() if ': ' in l),t)
db=sqlite3.connect(R+'research/records.db')
for i in (164902,164541,165367,164522,165059,165648,164603,163415,164041,164218,165157,163582,164204):
    r=db.execute('select date,title,notes from r where id=?',(i,)).fetchone(); print(i,r[0],r[1][-120:],'|',(r[2] or '')[-220:].replace('\n',' '))
root='augusta-vieira-cha-cha'
def walk(ok):
    c=collections.Counter()
    def w(p,g):
        h=P[p][0]
        for s in ('father','mother'):
            q=h.get(s)
            if q in P and h.get(s+'_grade','') in ok:
                c[q]+=1; w(q,g+1)
    w(root,0); return c
allg=('Confirmed by family','Confirmed','Proven','Archive record','Probable','Possible')
print(collections.Counter(h.get(s+'_grade') for h,t in P.values() for s in ('father','mother') if h.get(s) in P))
for ok in (allg,allg[:4]):
    c=walk(ok); print(len(P),'distinct',len(c),'places',sum(c.values()),c.most_common(3))
m={}
for p,(h,t) in P.items():
    s=h.get('spouse')
    if h.get('marriage_record'): m.setdefault((h['marriage_record'],frozenset([p,s])),h)
print('marriages',len(m),collections.Counter(h.get('marriage_place') for h in m.values()).most_common(),collections.Counter(h.get('marriage_grade') for h in m.values()))
print('firstnames',collections.Counter(h['name'].split()[0] for h,t in P.values()).most_common(4))
print('--extra')
def death(n):
    m=re.search(r'Faleceu[^0-9]{0,60}?(\d\d)[.-](\d\d)[.-](\d{4})',n or ''); return m and D.date(int(m[3]),int(m[2]),int(m[1]))
for i in (163148,163368,163783,165443,163582,164204,164218,165157,164541):
    r=db.execute('select date,title,notes from r where id=?',(i,)).fetchone(); d=death(r[2]); print(i,r[0],d,d and round((d-D.date.fromisoformat(r[0])).days/365.25,1),r[1][:60])
for i,d,t,n in db.execute("select id,date,title,notes from r where title like '%Francisco Coelho da Vera Cruz; Mãe: Antónia Pita%'"): print(i,d,death(n),t[:50])
tot=u5=n=nn=o90=old=0; ages=[]
for d,no in db.execute("select date,notes from r where src='canhas-baptism'"):
    x=death(no)
    if not d: continue
    b=D.date.fromisoformat(d); 
    if 1900<=b.year<=1909: tot+=1
    if x:
        a=(x-b).days/365.25
        if 0<=a<112:
            ages.append(a)
            if 1900<=b.year<=1909 and a<5: u5+=1
print('parish',len(ages),'1900s',u5,tot,sum(a>=90 for a in ages),sorted(ages)[-3:])
def chain(p,s):
    out=[p]
    while P[out[-1]][0].get(s) in P: q=P[out[-1]][0]; out.append(q[s]); 
    return out
x=chain('antonio-coelho-m1820','father'); print([(a,P[a][0].get('father_grade')) for a in x[:7]])
ds=[p for p,(h,t) in P.items() if re.search(r'dispens|degree of (kinship|consang)',t,re.I)]; print(len(ds),ds)
for p in ('manuel-de-amil-m1693','gaspar-afonso-m1601'):
    for q in P:
        if q.startswith(p[:12]): print(q,P[q][1][-900:])
