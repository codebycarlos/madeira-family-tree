exec(open('r.py').read().split("for par,n")[0])
A="filter.*.ContainsAllWords"
import q
def pr(d):
    print(d.get("Total"));[p(i) for i in d.get("Items") or []]
print("PS rest")
for y in ("PT/ABM/PPTS03/002/00002","PT/ABM/PPTS03/002/00003"):
    pass
seen=set()
for t in ("escravo baço","escravo preto","escravo forro","escrava preta","escrava baça","filho escrava","filha escrava","escravo 16","servo","serva","liberto","captivo","cativo","baço","baça"):
    for rid in ("631371","47511"):
        d=g({A:t,"filter.RootParent.Equal":rid})
        for i in d.get("Items") or []:
            if i["ID"] not in seen and "1600"<=str(i.get("UnitDateInitial"))<"1722":seen.add(i["ID"]);p(i)
for k in ("startIndex","skip","page","offset","start","pageIndex","StartIndex","from"):
    d=g({A:"escravo","filter.RootParent.Equal":"631371",k:"2" if "age" in k else "15"});print(k,[i.get("UnitDateInitial") for i in d.get("Items") or []][:12])
for t in ("Manuel de Amil","Felícia dos Santos Amil","Felícia dos Santos escravo","Amil escravo","Amil escrava","João Barreto de Amil","Amil forro","Amil preto"):
    print("ALL",t);pr(g({A:t}))
