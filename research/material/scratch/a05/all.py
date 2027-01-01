import json,re,sys
from s import *
def dump(words,ref,name):
    out=[];p=1
    while True:
        j=search(words,ref,p); it=[i.get('Item',i) for i in j['Items']]
        out+=it; print(name,p,len(out),j['Total'])
        if not it or len(out)>=j['Total'] or p>=30: break
        p+=1
    json.dump(out,open(name+'.json','w'))
dump('Canhas','PT/ABM/TJCPTS/*','court')
dump('Canhas testamento',None,'test')
dump('Canhas partilha',None,'part')
