import json,glob,sys,subprocess,time,urllib.parse
D=sys.argv[1]
def pr(x): print(x["ID"],str(x.get("UnitDateInitial"))[:10],str(x.get("UnitDateFinal"))[:10],x["DescriptionLevel"],x["CompleteUnitId"],str(x["UnitTitle"])[:140])
L=[x for n in (31,32) for x in json.load(open(f"{D}/data/{n}.json"))["Items"]]
print("earliest notarial"); [pr(x) for x in sorted(L,key=lambda x:str(x.get("UnitDateInitial") or "9"))[:8]]
time.sleep(10)
for q in ["livro de notas tabelião Ponta do Sol 1690","António Fernandes Jardim tabelião","cartório notarial Ponta do Sol livro","inventário Canhas escrava","inventário Canhas 1699","inventário Canhas mulata","João Barreto de Amil"]:
    u="https://arquivo-abm.madeira.gov.pt/api/descriptions/search?page=1&perPage=100&filter.*.ContainsAllWords="+urllib.parse.quote(q)
    r=subprocess.run(["curl","-sS","-m","60",u],capture_output=True,text=True)
    try:
        d=json.loads(r.stdout); print("\n##",q,d["Total"])
        for x in sorted(d["Items"],key=lambda x:str(x.get("UnitDateInitial") or "9"))[:9]: pr(x)
    except Exception as e: print(q,"FAIL",e)
    time.sleep(10.5)
print(); w=urllib.parse.quote("169509")
r=subprocess.run(["curl","-sSI","-m","30","https://arquivo-abm.madeira.gov.pt/descriptions/169509"],capture_output=True,text=True); print(r.stdout[:300])
