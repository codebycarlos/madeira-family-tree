import sqlite3,re,unicodedata
def n(x): return ''.join(c for c in unicodedata.normalize('NFD',(x or '').lower()) if unicodedata.category(c)!='Mn').replace('pitta','pita').replace('-',' ')
db=sqlite3.connect('file:records.db?mode=ro',uri=True)
R=db.execute("select id,date,title,notes from r where src='passport' order by date").fetchall()
def f(t,k):
    m=re.search(r'^'+k+r'\s*:\s*(.*)$',t,re.M); return m.group(1) if m else ''
def show(l,p):
    print('==',l)
    for i,d,t,o in R:
        N=n(o); T=n(t).split(':',1)[-1].split(', com destino')[0]
        pa=f(N,'pai'); ma=f(N,'mae'); c=f(N,'conjuge'); pc=f(N,r'pai d[oa] conjuge'); mc=f(N,r'mae d[oa] conjuge')
        if p(T,pa,ma,c,pc,mc): print(i,d,t.split(':',1)[-1],'|',o.replace('\n',' ')[:420])
h=lambda s,*w: all(x in s for x in w)
def pair(a,b): return lambda T,pa,ma,c,pc,mc: (a(pa) and b(ma)) or (a(pc) and b(mc))
def cpl(a,b): return lambda T,pa,ma,c,pc,mc: (a(T) and b(c)) or (b(T) and a(c))
show('Joao Vieira x Isabel (parents or couple)',lambda *z: pair(lambda x:h(x,'joao vieira'),lambda x:h(x,'isabel'))(*z) or cpl(lambda x:h(x,'joao vieira'),lambda x:h(x,'isabel'))(*z))
show('Joao Vieira x Maria da Silva couple',cpl(lambda x:h(x,'joao vieira'),lambda x:h(x,'maria da silva')))
show('Manuel Vieira x Maria da Silva children',pair(lambda x:h(x,'manuel vieira'),lambda x:h(x,'maria da silva')))
show('Joao Coelho x Maria de Jesus',lambda *z: pair(lambda x:h(x,'joao coelho'),lambda x:h(x,'maria'))(*z) or cpl(lambda x:h(x,'joao coelho'),lambda x:h(x,'maria'))(*z))
show('Francisco Coelho',lambda *z: h(z[0],'francisco coelho') or h(z[3],'francisco coelho'))
show('Antonio Coelho/da Silva Coelho x Antonia Pita / Francisca',lambda *z: pair(lambda x:h(x,'antonio','coelho'),lambda x:h(x,'antonia') or h(x,'francisca'))(*z) or cpl(lambda x:h(x,'antonio','coelho'),lambda x:h(x,'antonia'))(*z))
show('Manuel Rodrigues Baeta',lambda *z: any(h(x,'baeta') for x in z))
show('Jose Coelho x Maria da Silva',pair(lambda x:h(x,'jose coelho'),lambda x:h(x,'maria da silva')))
show('Francisco Vieira da Luz x Ana',pair(lambda x:h(x,'francisco vieira'),lambda x:h(x,'ana de jesus')))
show('Jose da Silva x Maria Joaquina/de Jesus',pair(lambda x:h(x,'jose da silva'),lambda x:h(x,'joaquina') or h(x,'maria de jesus')))
show('Applicant Joao Vieira b.~1869 / Maria da Silva dau. Isabel',lambda T,pa,ma,c,pc,mc:(h(T,'maria da silva') and h(ma,'isabel da silva')) or (h(c,'maria da silva') and h(mc,'isabel da silva')))
show('Mother Isabel da Silva, father unknown',lambda T,pa,ma,c,pc,mc:h(ma,'isabel da silva') and 'incog' in pa)
