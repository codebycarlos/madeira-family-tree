import json,subprocess,urllib.parse
S=[('PT/ABM/PPTS03/002*','Diogo Rodrigues Isabel','1640'),('PT/ABM/PPTS03/002*','Enes Branca','1640'),('PT/ABM/PCLT*/002*','João Rodrigues Maria Rodrigues','1720'),('PT/ABM/PCLT*/002*','Francisco Gonçalves Maria Gonçalves','1705'),('PT/ABM/PCLT*/002*','João Rodrigues Maria Gonçalves','1705')]
for ref,w,b in S:
    d={'page':1,'perPage':200,'filter.DescriptionLevel.In':'D','filter.CompleteUnitId.Like':ref,'filter.*.ContainsAllWords':w,'filter.UnitDateInitial.LessThan':b+'-01-01'}
    r=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(d)],capture_output=True)
    if r.returncode: print(w,r.stderr.decode(),flush=True); continue
    j=json.loads(r.stdout); print('##',ref,w,j['Total'],flush=True)
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),i.get('PhysLoc'),flush=True)
