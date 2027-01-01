exec(open('load.py').read())
import re
M={m:i+1 for i,m in enumerate('January February March April May June July August September October November December'.split())}
B={}
def pd(s):
    m=re.search(r'(\d{1,2}) ('+'|'.join(M)+r') (\d{4})',s)
    if m: return (int(m[3]),M[m[2]],int(m[1]))
for i,d in P.items():
    for k,g in (('born','front matter born'),('baptised','front matter baptism')):
        v=d.get(k)
        if v and i not in B:
            x=re.search(r'(\d{4})(-(\d\d))?(-(\d\d))?',v)
            B[i]=((int(x[1]),int(x[3] or 7),int(x[5] or 1)),g+' '+v)
    if i not in B:
        for l in d['body'].split('\n'):
            if re.search(r'(Probable baptism|Her baptism|His baptism)',l) and pd(l) and 'Children' not in l:
                B[i]=(pd(l),l.strip()[:90]);break
            if re.search(r'baptism is (Probably )?that of',l) and pd(l): B[i]=(pd(l),l.strip()[:90]);break
# hand additions read from page text
B.setdefault('diogo-fernandes-pita-m1641',((1618,3,3),''))
B.setdefault('bartolomeu-de-bairros-parent-m1724',((1659,7,1),'about 1658-60, from father remarriage'))
rows=[]
for i,(b,src) in B.items():
    d=P[i];m=d.get('married')
    if not m: print('NOMARR',i,b,src);continue
    x=re.match(r'(\d{4})(-(\d\d))?(-(\d\d))?',m)
    if not x: print('BAD',i,m);continue
    my=(int(x[1]),int(x[3] or 7),int(x[5] or 1))
    age=my[0]-b[0]-((my[1],my[2])<(b[1],b[2]))
    rows.append((age,i,b,m,d.get('marriage_grade'),d.get('marriage_record'),d.get('spouse'),src))
for r in sorted(rows): print(r)
print(len(rows))
A={r[1]:r for r in rows}
print('GAPS')
seen=set()
for r in rows:
    s=r[6]
    if s in A and (s,r[1]) not in seen:
        seen.add((r[1],s))
        print(r[1],r[2],s,A[s][2],'gap years %.1f'%((A[s][2][0]+A[s][2][1]/12)-(r[2][0]+r[2][1]/12)))
