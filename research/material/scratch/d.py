import sys,json
exec(open('/private/tmp/claude-501/s/941281921152/scratchpad/s.py').read().split("for q in")[0])
for q in sys.argv[1:]:
    r=g(B+q);print("##",q,r.get("CompleteUnitId"),r.get("UnitDateInitial"),r.get("UnitDateFinal"),r.get("UnitTitle"),"\n",str(r.get("ScopeContent"))[:6000 if q=="2635915" else 1300],r.get("err",""))
