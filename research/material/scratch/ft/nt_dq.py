import subprocess,urllib.parse,json,sys,time
for w in sys.argv[1:]:
  u='https://digitarq.arquivos.pt/api/docs/search?'+urllib.parse.urlencode({'query':w,'max':50,'fromIndex':0})
  time.sleep(1); o=subprocess.run(['./fetch.py',u],capture_output=True,text=True)
  if o.returncode: print('##',w,o.stderr[:200]); break
  j=json.loads(o.stdout); json.dump(j,open('nt_dq_last.json','w'),ensure_ascii=False)
  L=next((v for v in j.values() if isinstance(v,list)),[])
  print('##',w,{k:v for k,v in j.items() if not isinstance(v,(list,dict))},len(L))
  def val(x): return x.get('value') if isinstance(x,dict) else (val(x[0]) if isinstance(x,list) and x else x)
  for r in L[:50]:
    print(r.get('id'),val(r.get('referenceCode') or r.get('value')),val(r.get('dateInitial')),'|',str(val(r.get('title')) or r.get('label'))[:170])
