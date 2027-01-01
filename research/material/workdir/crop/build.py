import re,sqlite3
t=open('crop/r.tmpl').read()
ids=re.findall(r'\{(\d+)\}',t)
open('result-pita.md','w').write(re.sub(r'\{(\d+)\}',r'[\1](https://arquivo-abm.madeira.gov.pt/descriptions/\1)',t))
d=sqlite3.connect('records.db')
for i in ids: print(d.execute('select id,date,title from r where id=?',(i,)).fetchone())
