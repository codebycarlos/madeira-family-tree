exec(open('n.py').read())
for x in 'MF':
    l=[i for i in A if sex(i)==x and best[i]>=4]; print(x,len(l),C.Counter(first(P[i]['name']) for i in l).most_common(5))
for i in ['antonio-da-silva-coelho-m1861','antonio-coelho-m1820','antonio-da-silva-coelho-m1784','antonio-da-silva-coelho-m1754','antonio-coelho-parent-m1754','antonio-rodrigues-grandparent-m1754','antonia-pita-m1861','joao-rodrigues-castanho-m1773','joao-rodrigues-castanho-m1734','joao-rodrigues-castanho-parent-m1734','manuel-vieira-cha-cha-m1828','maria-fernandes-m1616','maria-fernandes-m1687','antonio-pita-m1571','maria-do-rosario-m1677']:
    d=P[i];print(i,d['name'],d.get('father'),d.get('father_grade'),d.get('parent_records'),d.get('marriage_record'),d.get('married'),best.get(i))
