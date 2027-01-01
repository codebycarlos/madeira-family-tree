import json,re
d={**json.load(open('/private/tmp/claude-501/s/941281921152/scratchpad/r.json')),**json.load(open('/private/tmp/claude-501/s/941281921152/scratchpad/r2.json'))}
for i,x in d.items():
    t=((x.get('UnitTitle') or '')+' || '+(x.get('ScopeContent') or '')).replace('\r','').replace('\n',' ')
    c=x.get('CompleteUnitId','')
    if re.search(r'Pai[^;|]*Manuel Vieira J[uú]nior',t) and 'Augusta' in t: print('AUG',i,c,t[:400])
    if re.search(r'Mãe[^;|]*: Augusta Pita(?! de)',t) and 'Vieira' in t and (x.get('UnitDateInitial') or '')>'1944': print('AUG?',i,c,t[:300])
    if re.search(r'Pai[^;]*(João Coelho|Francisco Coelho)',t) and re.search(r'Mãe[^;]*(Teixeira|Fernandes de Jesus|Maria da Conceição)',t): print('KID',i,c,(x.get('UnitDateInitial') or '')[:10],t[:700])
    if '/003/' in c and 'Vera Cruz' in t and 'Antónia' in t and c.startswith('PT/ABM/PPTS'): print('DTH',i,c,t[:300])
