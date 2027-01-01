import sys,re,collections,sqlite3,datetime as dt
sys.path.insert(0,'scripts'); import tree
P=tree.load()
# proven-only
slots=collections.Counter()
def walk(n,ok,g,D):
    for par,gr in tree.parents(P[n]):
        if gr in ok: slots[par]+=1; D.append(g+1); walk(par,ok,g+1,D)
D=[];walk('augusta-vieira-cha-cha',('Proven','Confirmed'),0,D);print('proven-only unique',len(slots),'slots',len(D),'maxgen',max(D))
slots.clear();D=[];walk('augusta-vieira-cha-cha',('Proven','Confirmed','Probable','Possible','Archive record'),0,D);print(len(slots),len(D),max(D))
for n in ['pedro-fernandes-portugues-m1610','pedro-martins-m1620','fernao-vieira-parent-m1599','felix-vieira-m1734','antonio-pita-m1571','maria-mother-of-manuel-de-amil','francisco-vieira-cha-cha-1901']:
    print(n,slots[n])
c=sqlite3.connect('research/records.db')
def q(w,src='canhas-marriage'):return c.execute(f"select id,date,title,notes from r where src='{src}' and ({w}) order by date").fetchall()
for w in ["title like '%escrav%' or notes like '%escrav%'","title like '%expost%' or notes like '%expost%'"]:
    for s in ('canhas-marriage','canhas-baptism','canhas-death'):
        r=q(w,s);print(w,s,len(r),[(x[0],x[1]) for x in r][:6])
print(c.execute("select min(date),max(date),count(*),src from r group by src").fetchall())
# civil margin deaths
for r in c.execute("select id,date,title,notes from r where src like 'civil%' and notes like '%alec%' order by date"):
    m=re.search(r'[Ff]aleceu[^.]*?(\d\d)[./-](\d\d)[./-](\d{4})',r[3] or '')
    if m and r[1][:2] in('18','19'):
        try: age=(dt.date(int(m[3]),int(m[2]),int(m[1]))-dt.date.fromisoformat(r[1][:10])).days/365.25
        except Exception: continue
        print('AGE',round(age,1),r[0],r[1],r[2][:110])
