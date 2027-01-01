import json,urllib.request,urllib.parse,time
A='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'
def q(p,n=1):
    u=A+urllib.parse.urlencode({**p,'perPage':n}); r=json.load(urllib.request.urlopen(u,timeout=60)); time.sleep(1); return r
for ser in ('001','002','003','004'):
    r=q({'filter.ReferenceCode.Like':f'PT/ABM/PPTS01/{ser}/_'}); print('SERIES',ser,r.get('Total'))
    if not r.get('Total'): continue
    for b in range(1,27 if ser=='001' else 16):
        c=f'PT/ABM/PPTS01/{ser}/{b:05d}'
        r=q({'filter.ReferenceCode.Like':c+'/_'})
        i=(r.get('Items') or [{}])[0]
        print(c[-9:],r.get('Total'),i.get('UnitDateInitial'),(i.get('UnitTitle') or '')[:130],'IMG' if i.get('HasDigitalRepresentation') else '')
