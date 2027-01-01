import json,sys,time,os,urllib.request
B='https://arquivo-abm.madeira.gov.pt/api'
for spec in sys.argv[1:]:
    y,n=spec.split(':')
    j=json.load(open(f'do{y}.json'))
    f={f['Name']:f for x in j for f in x['Files']}[n+'.jpg']
    out=f'{y}-{n}.jpg'
    if os.path.exists(out): continue
    time.sleep(2.5)
    d=urllib.request.urlopen(B+'/storage/storageobject?objectId='+f['DisseminationURL'],timeout=120).read()
    open(out,'wb').write(d); print(out,len(d))
