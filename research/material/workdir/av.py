import json,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search'
def q(**f):
    time.sleep(1.5)
    u=B+'?'+urllib.parse.urlencode(dict(page=1,perPage=50,**{'filter.'+k.replace('__','.').replace('STAR','*'):v for k,v in f.items()}))
    j=json.load(urllib.request.urlopen(u,timeout=90))
    print('##',f,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i)
        print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:300],'|',int(bool(i.get('HasDigitalRepresentation'))))
S='STAR__ContainsAllWords'
q(**{'RELS':''}) if False else None
C='CompleteUnitId__Like'
q(**{S:'João Vieira Alves Antónia Espírito Santo'})
q(**{S:'Francisco Vieira Chá-Chá Antónia Pita'})
q(**{S:'Alfredo Espírito Santo',C:'PT/ABM/CRCPTS*'})
q(**{'UnitTitle__ContainsAllWords':'recenseamento militar Ponta do Sol'})
q(**{'UnitTitle__ContainsAllWords':'recrutamento militar','UnitDateInitial__GreaterThan':'1930'})
q(**{'UnitTitle__ContainsAllWords':'passaportes','DescriptionLevel__In':'F'})
q(**{'UnitTitle__ContainsAllWords':'passaporte','DescriptionLevel__In':'SR'})
q(**{'UnitTitle__ContainsAllWords':'Processo de passaporte',C:'PT/ABM/GCFUN*','UnitDateInitial__GreaterThan':'1960'})
q(**{'UnitTitle__ContainsAllWords':'nascimento','UnitDateInitial__GreaterThan':'1930',C:'PT/ABM/CRCPTS/001*'})
