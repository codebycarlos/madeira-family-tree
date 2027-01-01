import json,sys,subprocess,urllib.parse,os,time
b=sys.argv[1]
f=sorted([x for o in json.load(open(f'crop_bapt/do{b}.json')) for x in (o.get('Files') or [])],key=lambda x:x['Name'])
for n in sys.argv[2:]:
    x=f[int(n)-1]; p=f'crop_bapt/{b}-{int(n):04d}.jpg'
    if not os.path.exists(p):
        t=time.time()
        r=subprocess.run(['./fetch.py','https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']}),p],capture_output=True)
        if r.returncode: print('ERR',n,r.stderr.decode()); sys.exit(1)
        print(p,round(time.time()-t,1),flush=True)
