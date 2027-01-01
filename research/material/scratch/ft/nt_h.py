import json,subprocess,urllib.parse,sys
# catalogue metadata only: court/notarial entries that mention the two parishes
out={}
for ref in ('PT/ABM/JOFUN*','PT/ABM/JRC*'):
  for w in ('Canhas','Ponta do Sol'):
    page=1
    while page<=8:
      u='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode({'page':page,'perPage':200,'filter.CompleteUnitId.Like':ref,'filter.*.ContainsAllWords':w})
      o=subprocess.run(['./fetch.py',u],capture_output=True,text=True)
      if o.returncode: print(o.stderr); break
      d=json.loads(o.stdout)
      for i in d['Items']:
        i=i.get('Item',i); out[i['ID']]=[i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),i.get('ScopeContent') or '',bool(i.get('HasDigitalRepresentation'))]
      if page*200>=d['Total'] or not d['Items']: break
      page+=1
    print(ref,w,d['Total'],page)
json.dump(out,open('nt.json','w'),ensure_ascii=False); print(len(out))
