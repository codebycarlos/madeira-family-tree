import sqlite3,re,datetime as dt,statistics as st
c=sqlite3.connect('research/records.db')
M='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
def find(word,t):
    m=re.search(word+r'[^\n;]{0,60}?(\d{4})-(\d\d)-(\d\d)',t)
    if m: g=(int(m[1]),int(m[2]),int(m[3]))
    else:
        m=re.search(word+r'[^\n;]{0,60}?\b(\d{1,2})[./](\d{1,2})[./](\d{4})',t)
        if not m: return None
        g=(int(m[3]),int(m[2]),int(m[1]))
    try: return dt.date(*g)
    except: return None
d=[];m=[]
for i,date,title,n in c.execute("select id,date,title,notes from r where src='canhas-baptism'"):
    try: b=dt.date.fromisoformat(date[:10])
    except: continue
    x=find(r'(?:[Ff]alec|[Óó]bito)',n or '')
    if x and x>=b: d.append(((x-b).days/365.25,title,i,str(b),str(x)))
    x=find(r'[Cc]as(?:ou|amento)',n or '')
    if x and 10<(x-b).days/365.25<90: m.append(((x-b).days/365.25,title,i,str(b),str(x)))
for l in (d,m):
    l.sort(); print(len(l),st.median(a[0] for a in l))
    for a in l[:6]+l[-6:]: print(round(a[0],1),a[1:])
print('u5',sum(a[0]<5 for a in d),'90+',sum(a[0]>=90 for a in d))
fam=re.compile('163148|163368|163582|163783|164204|164218|165157|165443')
for a in d+m:
    if fam.search(str(a[2])) : print('FAM',a)
    if re.search('Pai: (Francisco Coelho|João Vieira Chá|João Vieira Xá)',a[1]) or re.search('Coelho da Vera Cruz; Mãe: Antónia Pita',a[1]): print('SIB',round(a[0],1),a[1:])
