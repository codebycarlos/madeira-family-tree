import json,subprocess,time,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'
def q(p):
    time.sleep(2)
    d=json.loads(subprocess.check_output(['curl','-s',B+urllib.parse.urlencode(p)]))
    print('==',p,d.get('TotalItemCount',d.get('TotalItems')),len(d['Items']))
    for i in d['Items'][:40]:
        print(i['ID'],i.get('CompleteUnitId'),(i.get('UnitTitle') or '')[:100],i.get('UnitDateInitial'),i.get('UnitDateFinal'))
for t in ['Câmara Eclesiástica','dispensa matrimonial','dispensas','Mandado dispensa']:
    q({'filter.UnitTitle.ContainsAllWords':t,'perPage':50})
q({'filter.CompleteUnitId.Like':'PT/ABM/AZ*','filter.UnitTitle.ContainsAllWords':'Diocese','perPage':50})
