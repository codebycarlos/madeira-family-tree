import json,subprocess,sys,urllib.parse
FT='/private/tmp/claude-501/s/941281921152/scratchpad/ft'
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u):
    r=subprocess.run([FT+'/fetch.py',u],capture_output=True,cwd=FT)
    if r.returncode: sys.exit(r.stderr.decode()[-400:])
    return r.stdout
def s(per=60,**f):
    q=dict(page=1,perPage=per);q.update({'filter.'+k:v for k,v in f.items()})
    return json.loads(get(B+'/descriptions/search?'+urllib.parse.urlencode(q)))
if __name__=='__main__':
    for a in sys.argv[1:]:
        f=dict(x.split('=',1) for x in a.split(';'))
        d=s(**f);print('==',a,d['Total'])
        for i in d['Items']:
            i=i.get('Item',i);print(i['ID'],i.get('CompleteUnitId'),i.get('DescriptionLevel'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:250].replace('\n',' '),'|',i.get('HasDigitalRepresentation'))
