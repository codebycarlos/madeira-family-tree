import sys,json,time,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'
def search(**f):
    p=1;out=[]
    while True:
        time.sleep(2.2)
        j=json.loads(fetch(B+urllib.parse.urlencode({'page':p,'perPage':100,**f})))
        items=[i.get('Item',i) for i in j['Items']]
        out+=items
        if not items or len(out)>=j['Total'] or p>=6: return j['Total'],out
        p+=1
def show(t,out):
    print('total',t,'got',len(out))
    for i in out:
        print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('DescriptionLevel'),i.get('HasDigitalRepresentation'),i.get('Parent'),i.get('UnitTitle'))
