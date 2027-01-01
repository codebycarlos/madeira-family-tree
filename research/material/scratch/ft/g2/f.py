import json,sys,urllib.parse
sys.path.insert(0,'.')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
def s(words,lo,hi):
    d=json.loads(fetch(B+'/descriptions/search?'+urllib.parse.urlencode({'page':1,'perPage':100,'filter.CompleteUnitId.Like':'PT/ABM/PPTS03/001*','filter.*.ContainsAllWords':words,'filter.UnitDateInitial.GreaterThan':lo,'filter.UnitDateInitial.LessThan':hi})))
    print('##',words,lo,hi,d['Total'],flush=True)
    for i in d['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('UnitDateInitial'),i.get('UnitTitle'),i.get('PhysLoc'),i.get('HasDigitalRepresentation'),flush=True)
s('Francisco Costa Maria Jesus','1792','1815')
s('José Silva Gaspar Maria','1818','1845')
