import sys,json,time,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
def clean(s): return (s or '').replace('\n',' ')
for a in sys.argv[1:]:
    f=dict(x.split('=',1) for x in a.split(';'))
    time.sleep(2.2)
    try: d=json.loads(fetch('https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(dict({'page':1,'perPage':50},**f))))
    except SystemExit as e: print(a,e); continue
    print('==',a,d['Total'])
    for i in d['Items'][:int(__import__('os').environ.get('N','30'))]:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('Level') or i.get('DescriptionLevel') or '',clean(i.get('UnitTitle'))[:150],'|',clean(i.get('ScopeContent'))[:200],'img' if i.get('HasDigitalRepresentation') else '')
