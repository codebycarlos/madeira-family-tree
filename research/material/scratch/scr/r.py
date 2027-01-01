import sys;sys.path.insert(0,'.')
from q import g
import re
def run(p,maxn=600):
    out=[];s=0;tot=None
    while s<maxn:
        d=g({**p,"startIndex":s,"skip":s,"take":100,"limit":100,"maxResults":100});tot=d.get("Total");it=d.get("Items") or []
        new=[i for i in it if i["ID"] not in {o["ID"] for o in out}]
        if not new:break
        out+=new;s+=len(it)
    return tot,out
def p(i):print("  ",i.get("UnitDateInitial"),i.get("CompleteUnitId"),i["ID"],i.get("UnitTitle"),"|",(i.get("ScopeContent") or "")[:250].replace("\r\n"," "))
for par,n in (("PPTS01","Canhas"),("PPTS03","Ponta do Sol")):
    rid="47511" if n=="Canhas" else None
    if not rid:
        for i in run({"filter.UnitTitle.ContainsExactPhrase":"Paróquia da Ponta do Sol"},100)[1]:
            if i.get("CompleteUnitId")=="PT/ABM/PPTS03":rid=str(i["ID"])
    print("#####",n,rid)
    for w in ("escravo","escrava","forro","forra","preto","preta","mulato","mulata","negros","Amil"):
        for f in ("filter.*.ContainsAllWords",):
            t,o=run({f:w,"filter.RootParent.Equal":rid})
            print("==",w,t,len(o))
            for i in sorted(o,key=lambda i:i.get("UnitDateInitial") or "")[:25]:p(i)
