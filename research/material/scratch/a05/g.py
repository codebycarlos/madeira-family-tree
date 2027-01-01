import json,re,unicodedata
def n(s): return unicodedata.normalize('NFD',s or '').encode('ascii','ignore').decode().lower()
A={}
for f in ['court','test','part']:
    for i in json.load(open(f+'.json')): A[i['ID']]=i
import collections
print(len(A))
for i in sorted(A.values(),key=lambda i:str(i.get('UnitDateInitial'))):
    t=n(str(i.get('UnitTitle'))+' '+str(i.get('ScopeContent'))); r=i.get('CompleteUnitId') or ''
    y=str(i.get('UnitDateInitial'))[:4]
    if y>'1895' or 'PPTS' in r or '/PRQ' in r: continue
    if re.search(r'pit+a\b|coelho|cruz|caetano|fernandes da cova|(ana|anna) (vieira|de jesus)|sebastiana',t):
        print(i['ID'],r,y,i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:230],i.get('HasDigitalRepresentation'))
