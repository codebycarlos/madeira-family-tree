import json,re
d=json.load(open('/private/tmp/claude-501/s/941281921152/scratchpad/r.json'))
for i,x in sorted(d.items(),key=lambda k:k[1].get('UnitDateInitial') or ''):
    t=(x.get('UnitTitle') or '')+' || '+(x.get('ScopeContent') or '').replace('\r','').replace('\n',' ')
    y=(x.get('UnitDateInitial') or '')[:10]
    if y>='1890' and re.search('Vera Cruz|Augusta Pita',t): print(i,x.get('CompleteUnitId','')[9:18],y,t[:420])
