from s import *
j=get(B+'/descriptions/2933257'); print({k:(str(v)[:2000]) for k,v in j.items() if k in('ScopeContent','HasActiveChildren','Dimensions','Children')})
q={'page':1,'perPage':100,'filter.CompleteUnitId.Like':'PT/ABM/ACPTS*'}
j=get(B+'/descriptions/search?'+urllib.parse.urlencode(q)); print(j['Total'])
for i in j['Items']:
    i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),str(i.get('UnitDateInitial'))[:4],str(i.get('UnitDateFinal'))[:4],i.get('UnitTitle'),i.get('HasDigitalRepresentation'))
for ref in ['PT/ABM/JOFUN*']:
    for w in ['Canhas','Coelho','Pita','Caetano Vieira']:
        j=search(w,ref); print('==',w,j['Total'])
        for i in j['Items']:
            i=i.get('Item',i); y=str(i.get('UnitDateInitial'))[:4]
            if y>='1815': print(i['ID'],i.get('CompleteUnitId'),y,i.get('UnitTitle'),(i.get('ScopeContent') or '')[:150],i.get('HasDigitalRepresentation'))
