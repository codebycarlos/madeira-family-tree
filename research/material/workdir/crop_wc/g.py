import json,subprocess,urllib.parse,sys,os
a,b=int(sys.argv[1]),int(sys.argv[2])
fs=sorted([f for r in json.load(open('img/book5094.json')) for f in r['Files']],key=lambda x:x['Name'])
for n in range(a,b):
  p=f'img/b5094-{n:04d}.jpg'
  if os.path.exists(p) and os.path.getsize(p)>50000: o=p
  else:
    o=f'crop_wc/p{n:04d}.jpg'
    if not os.path.exists(o):
      r=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}),o],capture_output=True,text=True)
      if r.stderr: sys.exit(r.stderr)
  print(o)
