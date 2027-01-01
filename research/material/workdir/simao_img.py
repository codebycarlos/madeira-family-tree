import json,re,subprocess,sys,urllib.parse
A='https://arquivo-abm.madeira.gov.pt/api/'
i=sys.argv[1]
s=subprocess.check_output(['./fetch.py',A+f'descriptions/{i}/digitalobjects']).decode()
for k,v in enumerate(dict.fromkeys(re.findall(r'vault://DISSEMINATION/[A-F0-9]+',s)),1):
    p=f'img/simao-{i}-{k}.jpg'; subprocess.check_call(['./fetch.py',A+'storage/storageobject?'+urllib.parse.urlencode({'objectId':v}),p]); print(p)
    if k==3: break
