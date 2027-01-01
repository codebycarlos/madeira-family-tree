exec(open('v.py').read().split("root=")[0])
print(db.execute('select notes from r where id=163783').fetchone())
print(P['antonio-da-silva-coelho-m1861'][0].get('father'),P['antonio-da-silva-coelho-m1861'][0].get('father_grade'))
for rec in '170171 170202 170402 169639 169011 168457 167982 170167 170169 170266 170368 169664 169919 168562 168592 169243 168412 167603 166402 169321'.split():
    hits=[p for p,(h,t) in P.items() if h.get('marriage_record')==rec]
    ev=any(re.search(r'dispens|degree',P[p][1],re.I) for p in hits)
    rep=[l for f in os.listdir(R+'research/reports') if f.endswith('.md') for l in open(R+'research/reports/'+f) if rec in l and re.search(r'dispens|degree|\b[34](rd|th)\b',l,re.I)]
    print(rec,len(hits),ev,len(rep))
