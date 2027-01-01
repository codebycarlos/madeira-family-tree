exec(open('load.py').read())
import re
for i,d in P.items():
    ls=[l for l in d['body'].split('\n') if re.search(r'(?i)widow|remarr|married again|second (wife|husband|marriage)|first (wife|husband|marriage)',l)]
    if ls: print(i,d.get('married'),d.get('marriage_record'),d.get('marriage_grade'),'|',' // '.join(ls)[:500])
couples=set()
for i,d in P.items():
    if d.get('married'): couples.add((d.get('marriage_record'),d.get('married')))
print('dated marriages',len(couples),'people with marriage',sum(1 for d in P.values() if d.get('married')))
for i,d in P.items():
    if re.match(r'manuel-da-silva.*m1716|manuel.*m1716',i): print(i,d.get('spouse'),d.get('married'),d.get('marriage_record'),d.get('marriage_grade'),d['body'][:700])
