import json,re,subprocess,sys,time,urllib.parse,os
D=sys.argv[1]
Q="""Barreto de Amil
Felícia dos Santos escrava
Felícia dos Santos Amil
João Barreto Canhas
João Barreto testamento
João Barreto notário
Barreto Amil escrava
servo Amil""".split("\n")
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
