from s import *
def show(ref,w,lo='1819',hi='1940',lim=60):
    j=search(w,ref); print('==',ref,w,j['Total']); n=0
    for i in j['Items']:
        i=i.get('Item',i); y=str(i.get('UnitDateInitial'))[:4]
        if lo<=y<=hi:
            n+=1
            if n<=lim: print(i['ID'],i.get('CompleteUnitId'),y,i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:250].replace('\n',' '),i.get('HasDigitalRepresentation'))
for w in ['Vera Cruz','João Coelho','Anna Pitta','Manuel Coelho','Caetano Vieira','Maria Coelho Canhas','José Coelho Canhas']:
    show('PT/ABM/TJCPTS*',w)
for w in ['Canhas','Ponta do Sol inventário Coelho']:
    show('PT/ABM/TJCFUN*',w,'1834','1890',40)
