import os,re,sqlite3,unicodedata,datetime as D,statistics
P={}
for f in os.listdir('people'):
    t=open('people/'+f).read(); parts=t.split('---\n')
    P[f[:-3]]=(dict(l.split(': ',1) for l in (parts+[''])[1].splitlines() if ': ' in l),t)
def n(s): return ''.join(x for x in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(x)).replace('tt','t').replace('manoel','manuel').replace('izabel','isabel').replace('mathilde','matilde')
rows={r[0]:r for r in sqlite3.connect('research/records.db').execute('select id,date,title,notes,src from r')}
def death(r):
    m=re.search(r'Faleceu[^0-9]{0,60}?(\d\d)[.-](\d\d)[.-](\d{4})',r[3] or '')
    if m: return f'{m[3]}-{m[2]}-{m[1]}'
    m=re.search(r'Faleceu[^0-9]{0,60}?(\d{4})-(\d\d)-(\d\d)',r[3] or '')
    if m: return '-'.join(m.groups())
def age(a,b):
    try: return (D.date.fromisoformat(b[:10])-D.date.fromisoformat(a[:10])).days/365.25
    except: return None
def parse(r): return re.search(r':\s*([^.]+)\.\s*Pai:\s*([^;]+);\s*Mãe:\s*([^|\n]+)',r[2] or '')
# every baptism in the catalogue extract whose two parents carry the names of a couple in the tree
couples={}
for p,(h,t) in P.items():
    f,m=h.get('father','unknown'),h.get('mother','unknown')
    if f in P and m in P: couples.setdefault((n(P[f][0]['name']),n(P[m][0]['name'])),[]).append(p)
kids=[]
for r in rows.values():
    if 'batismo' not in r[2].lower(): continue
    x=parse(r)
    if x and (n(x[2].strip()),n(x[3].strip())) in couples: kids.append((r,x))
print('name-matched baptisms',len(kids),'with death note',sum(bool(death(r)) for r,x in kids))
for r,x in sorted(kids,key=lambda k:k[0][1]):
    d=death(r)
    if d: print(r[0],r[1],d,round(age(r[1],d) or -1,1),x[1],'|',x[2],'/',x[3].strip(),'|line:',couples[(n(x[2].strip()),n(x[3].strip()))], '|', re.findall(r'nascid\w[^.]*',r[3]))
print('---died notes, any tree sibling ids')
ids={int(i) for h,t in P.values() for l in re.findall(r'- Siblings[^\n]*',t) for i in re.findall(r'descriptions/(\d+)',l)}
for i in ids:
    r=rows.get(i)
    if r and death(r): print(i,r[2],r[1],death(r))
# parish-wide
L=[];bad=0
for r in rows.values():
    if r[4]=='canhas-baptism' and death(r):
        a=age(r[1],death(r))
        if a is None or a<0 or a>112: bad+=1
        else: L.append((a,r[0],r[1],death(r),r[2]))
L.sort()
print('PARISH n',len(L),'bad',bad,'median',statistics.median(x[0] for x in L),'<1',sum(x[0]<1 for x in L),'<5',sum(x[0]<5 for x in L),'<18',sum(x[0]<18 for x in L),'80+',sum(x[0]>=80 for x in L),'90+',sum(x[0]>=90 for x in L),'100+',sum(x[0]>=100 for x in L))
print('baptisms',sum(r[4]=='canhas-baptism' for r in rows.values()), min(x[2] for x in L),max(x[2] for x in L))
for x in L[:8]+L[-8:]: print(x)
print('---decades')
for d in range(1860,1920,10):
    a=[x[0] for x in L if d<=int(x[2][:4])<d+10]; b=sum(r[4]=='canhas-baptism' and bool(r[1]) and d<=int(r[1][:4])<d+10 for r in rows.values())
    if a: print(d,b,len(a),sum(x<1 for x in a),sum(x<5 for x in a),round(statistics.median(a),1))
for i in (159524,163415,163582,164041,164204,164218,164522,164603,165059,165367,165648,160656,161180,164165,165443,165157): 
    if i in rows: print(i,rows[i][1],rows[i][2][-90:],'|',(rows[i][3] or '')[-200:].replace('\n',' '))
