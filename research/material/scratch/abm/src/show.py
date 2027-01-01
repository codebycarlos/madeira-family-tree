import json,glob,sys,re
D=sys.argv[1]; lo,hi=int(sys.argv[2]),int(sys.argv[3]); seen=set()
kw=re.compile(r"escrav|cativ|forr[ao]|alforri|mulat|pret[ao]|Amil|Canhas|Ponta do Sol",re.I)
for f in sorted(glob.glob(D+"/data/*.json")):
    if not lo<=int(f[-7:-5])<=hi: continue
    for x in json.load(open(f))["Items"]:
        a=str(x.get("UnitDateInitial") or "")[:4]; b=str(x.get("UnitDateFinal") or a)[:4]
        if x["ID"] in seen or not(a.isdigit() and int(a)<=1720 and (not b.isdigit() or int(b)>=1640)): continue
        seen.add(x["ID"]); s=" ".join(str(x.get("ScopeContent") or "").split())
        sn=[]; e=0
        for m in kw.finditer(s):
            if m.start()>=e: sn.append(s[max(0,m.start()-90):m.end()+130]); e=m.end()+130
        print(f"[{f[-7:-5]}] {x['ID']} {a}-{b} {x['DescriptionLevel']} {x['CompleteUnitId']} dig={x.get('HasDigitalRepresentation')} | {str(x['UnitTitle']).strip()[:200]} || {' … '.join(sn)[:1100]}\n")
