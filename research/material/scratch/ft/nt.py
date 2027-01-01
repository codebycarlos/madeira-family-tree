import json,sys,subprocess,urllib.parse
# nt.py N key=value ... (one search; N rows)
n=int(sys.argv[1]);p=dict(page=1,perPage=n,**dict(a.split('=',1) for a in sys.argv[2:]))
o=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(p)],capture_output=True,text=True)
if o.returncode: sys.exit(o.stderr)
d=json.loads(o.stdout);print('==',sys.argv[2:],d['Total'])
for i in d['Items']:
  i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('DescriptionLevel'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),'IMG' if i.get('HasDigitalRepresentation') else '','|',(i.get('ScopeContent') or '')[:300].replace('\n',' '))
