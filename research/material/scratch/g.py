import json,glob,re,sys
seen=set()
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    d=json.load(open(f)); print('\n#',f.split('/')[-1],d['Total'])
    for i in d['Items']:
        if i['ID'] in seen: continue
        seen.add(i['ID'])
        s=json.dumps({k:v for k,v in i.items() if isinstance(v,str)},ensure_ascii=False)
        m=[s[max(0,x.start()-130):x.end()+130] for x in re.finditer(r'militar|soldado|alferes|capitão|\bpadre\b|[Cc]ónego|guerra',s)][:2]
        print('-',i['ID'],i.get('UnitDateInitial'),i['CompleteUnitId'],(i.get('UnitTitle')or'')[:170],'=>',m)
    if 'militar' in f: print('HL',json.dumps(d.get('Highlighting'),ensure_ascii=False)[:1200])
