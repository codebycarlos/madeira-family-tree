import json,subprocess,sys,urllib.parse
for w,a,b in [("casamento Álvaro Rodrigues Maria Rodrigues",'1560-01-01','1620-01-01'),("casamento André Fernandes Maria Fernandes",'1580-01-01','1645-01-01'),("casamento Manuel Pires Isabel Gonçalves",'1560-01-01','1605-01-01'),("casamento João Rodrigues Maria Rodrigues Calheta",'1680-01-01','1716-01-01'),("casamento Lucas Delgado",'1590-01-01','1645-01-01'),("casamento Francisco Gonçalves Delgado",'1640-01-01','1700-01-01'),("Arco da Calheta casamentos",'1500-01-01','1760-01-01')]:
    d={'page':1,'perPage':50,'filter.*.ContainsAllWords':w,'filter.UnitDateInitial.LessThan':b}
    r=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(d)],capture_output=True)
    if r.returncode: print(w,r.stderr.decode()); continue
    j=json.loads(r.stdout); print('##',w,j['Total'],flush=True)
    for i in j['Items']:
        i=i.get('Item',i)
        if (i.get('UnitDateInitial') or '9')>=a: print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),i.get('PhysLoc'),flush=True)
