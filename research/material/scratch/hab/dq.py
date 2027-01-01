import sys,json,subprocess,urllib.parse
FT='/private/tmp/claude-501/s/941281921152/scratchpad/ft'
for q in sys.argv[1:]:
    fr=0
    while True:
        u='https://digitarq.arquivos.pt/api/docs/search?'+urllib.parse.urlencode(dict(query=q,max=50,fromIndex=fr))
        r=subprocess.run([FT+'/fetch.py',u],capture_output=True)
        if r.returncode: print('##',q,r.stderr.decode()[-150:]);break
        j=json.loads(r.stdout)
        if fr==0: print('##',q,'total',j.get('total'))
        for d in j['results']:
            print(d['id'],d['value'],((d.get('dateInitial')or{}).get('value')or'')[:4], ' / '.join(t['value'] for t in d.get('titles',[])),d.get('filesCount'))
        fr+=len(j["results"]) or 999
        if fr>=min(j.get('total') or 0,200): break
