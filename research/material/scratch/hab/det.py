import sys,json,subprocess
FT='/private/tmp/claude-501/s/941281921152/scratchpad/ft'
def vals(o,k=''):
    if isinstance(o,dict):
        for a,b in o.items(): yield from vals(b,a if a not in('value',) else k)
    elif isinstance(o,list):
        for b in o: yield from vals(b,k)
    elif isinstance(o,str) and len(o)>40 or (isinstance(o,str) and k in('titles','presentQuota')): yield k,o
for i in sys.argv[1:]:
    r=subprocess.run([FT+'/fetch.py','https://digitarq.arquivos.pt/api/docs/details/'+i],capture_output=True)
    print('##',i, r.stderr.decode()[-100:])
    if r.stdout:
        s=set()
        for k,v in vals(json.loads(r.stdout)):
            if v not in s: s.add(v);print(k,':',v[:1500])
