import subprocess,urllib.parse,json,sys,time
for w in sys.argv[1:]:
  n=0;tot=1;s=''
  while n<min(tot,200):
    u='https://digitarq.arquivos.pt/api/docs/search?'+urllib.parse.urlencode({'query':w,'max':50,'fromIndex':n}); time.sleep(1)
    o=subprocess.run(['./fetch.py',u],capture_output=True,text=True)
    if o.returncode: print(o.stderr[:200]); sys.exit()
    j=json.loads(o.stdout); tot=j['total']; R=j.get('results') or []
    if not R: break
    n+=len(R)
    for r in R:
      d=(r.get('dateInitial') or {}).get('value') or ''; t=(r.get('titles') or [{}])[0].get('value','')
      if d[:4]<'1800' : s+=f"{r['id']} {r['value']} {d} | {t[:200]}\n"
  print('##',w,tot,n); print(s)
