from s import *
for i in ['2635918','2805403','2635915','389126']:
    j=get(B+'/descriptions/'+i); print(i,json.dumps({k:v for k,v in j.items() if v and k not in('Children',)},ensure_ascii=False)[:2500])
for w in ['Administração do Concelho da Ponta do Sol','Julgado Ponta do Sol inventário','Juízo ordinário Ponta do Sol órfãos','testamentos Ponta do Sol livro registo']:
    j=search(w); print('==',w,j['Total'])
    for i in j['Items'][:40]:
        i=i.get('Item',i); r=i.get('CompleteUnitId') or ''
        if r.count('/')<5 and 'PRQ' not in r: print(i['ID'],r,str(i.get('UnitDateInitial'))[:4],str(i.get('UnitDateFinal'))[:4],i.get('UnitTitle'))
