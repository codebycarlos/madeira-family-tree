import json,glob,re,sys
seen=set()
K=re.compile(r'milit|soldad|alferes|capit[aã]o|sargent|\bcabo\b|padre|presb[ií]t|cl[eé]rig|c[oó]nego|vig[aá]rio|professor|regedor|ordenan|g[eé]nere|patrim[oó]nio|guerra|Fran[cç]a|[AÁ]frica|comend|juiz|vereador|escriv',re.I)
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    try:d=json.load(open(f))
    except Exception:continue
    print('\n#',f.split('/')[-1],d.get('Total'), [k for k in d if k!='Items'])
    for i in d['Items']:
        t=(i.get('UnitTitle')or'')+' || '+(i.get('ScopeContent')or'').replace('\n',' ')
        if i['ID'] in seen or not K.search(t):continue
        seen.add(i['ID']);print('-',i['ID'],i.get('UnitDateInitial'),i.get('CompleteUnitId'),t[:480])
