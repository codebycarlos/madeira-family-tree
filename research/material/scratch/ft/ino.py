import json,subprocess,sys,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u,o=None):
    r=subprocess.run(['./fetch.py',u]+([o] if o else []),capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode())
    return r.stdout
def files(i): return [x for o in json.loads(get(f'{B}/descriptions/{i}/digitalobjects')) for x in (o.get('Files') or [])]
def img(i,names=None):
    fs=files(i); print(i,len(fs),[f['Name'] for f in fs][:6])
    for f in fs:
        if (names and f['Name'] in names) or (not names and len(fs)<5):
            p=f'crop_i/{i}-{f["Name"]}'; get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':f['DisseminationURL']}),p); print(p)
def search(**f):
    j=json.loads(get(B+'/descriptions/search?'+urllib.parse.urlencode(dict(page=1,perPage=100,**f))))
    print('##',f,j['Total'])
    for i in j['Items']:
        i=i.get('Item',i); print(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:250].replace('\n',' '),'|',i.get('PhysLoc'),i.get('HasDigitalRepresentation'))
