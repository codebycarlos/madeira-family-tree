from list import *
for w in ['óbitos Ponta do Sol 1911','óbitos Ponta do Sol 1920','registo civil óbitos Ponta do Sol','óbitos Canhas 1912']:
    t,out=search(**{'filter.*.ContainsAllWords':w})
    print('==',w,t)
    show(t,[o for o in out if 'PPTS' not in (o.get('CompleteUnitId') or '') or o.get('UnitDateInitial','')[:4]>'1910'][:150])
