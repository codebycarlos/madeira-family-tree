import json,re,subprocess,sys,time,urllib.parse,os
D=sys.argv[1]
Q="""Amil Canhas
Amil Ponta do Sol
Amil escravo
Amil forra
Amil forro
Amil alforria
Amil cativa
Amil testamento
Amil inventário
Manuel de Amil
alforria Canhas
alforria Ponta do Sol
carta de alforria
escrava Canhas
escravo Canhas
escravos Canhas
escrava Ponta do Sol
escravo Ponta do Sol
escravos Ponta do Sol
cativa Canhas
cativa Ponta do Sol
cativo Ponta do Sol
forra Canhas
forra Ponta do Sol
forro Canhas
mulata Canhas
mulata Ponta do Sol
preta Ponta do Sol
testamento Canhas
testamento Ponta do Sol
inventário Canhas
notarial Ponta do Sol
notas Ponta do Sol
tabelião Ponta do Sol
liberdade escrava
Canhas casamentos
Canhas óbitos
Canhas batismos""".split("\n")
time.sleep(10)
for i,q in enumerate(Q):
    u="https://arquivo-abm.madeira.gov.pt/api/descriptions/search?page=1&perPage=100&filter.*.ContainsAllWords="+urllib.parse.quote(q)
    r=subprocess.run(["curl","-sS","-m","60",u],capture_output=True,text=True)
    try:
        d=json.loads(r.stdout); json.dump(d,open(f"{D}/data/{i:02}.json","w"))
        it=d["Items"]; tot={k:v for k,v in d.items() if k!="Items" and isinstance(v,(int,float))}
        n=0
        for x in it:
            a=str(x.get("UnitDateInitial") or "")[:4]; b=str(x.get("UnitDateFinal") or a)[:4]
            if a.isdigit() and int(a)<=1720 and (not b.isdigit() or int(b)>=1640): n+=1
        print(q,"| items",len(it),tot,"in-range",n,flush=True)
    except Exception as e: print(q,"FAIL",e,r.stdout[:150],r.stderr[:150],flush=True)
    time.sleep(10.5)
