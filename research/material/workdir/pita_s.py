import json,time,urllib.request,urllib.parse
def show(flt,n=100):
    time.sleep(2)
    d=json.load(urllib.request.urlopen('https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'+urllib.parse.urlencode(dict(page=1,perPage=n,**flt)),timeout=90))
    print('total',d['Total'])
    for i in d['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('UnitDateInitial'),i.get('PhysLoc'),i.get('UnitTitle'))
