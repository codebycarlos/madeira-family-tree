import json,subprocess,sys,urllib.parse
def q(**k):
    k={'page':1,'perPage':100,**k}
    p=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(k)],capture_output=True,text=True)
    if p.returncode: print('ERR',p.stderr[-150:]);return
    j=json.loads(p.stdout);print('==',k,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i);print(i.get('ID'),i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),i.get('HasDigitalRepresentation'))
q(**{'filter.CompleteUnitId.Like':'PT/ABM/PPTS01/*','filter.DescriptionLevel.In':'DC','filter.UnitDateInitial.LessThan':'1660-01-01'})
q(**{'filter.CompleteUnitId.Like':'PT/ABM/PSVC*','filter.DescriptionLevel.In':'DC','filter.UnitDateInitial.LessThan':'1640-01-01'})
