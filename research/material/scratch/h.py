import json,re,sys,time,subprocess
D=sys.argv[1]; seen=set()
S=re.compile(r'Ch[aá][ -]?[Cc]h[aá]|Vera Cruz|Vieira da Luz|Silva Gaspar|\bPita\b')
def get(q,p):
    time.sleep(6)
    r=subprocess.run(['curl','-s','-m','60','-G','https://arquivo-abm.madeira.gov.pt/api/descriptions/search','--data-urlencode',f'page={p}','--data-urlencode','perPage=50','--data-urlencode','filter.*.ContainsAllWords='+q],capture_output=True,text=True).stdout
    try:return json.loads(r)
    except Exception:print('ERR',q,p,r[:150]);return {'Items':[],'Total':0}
for q in ["Vieira Chá-chá","Vieira Chá-chá militar","Vieira da Luz serviço militar","Silva Gaspar serviço militar","Pita serviço militar Ponta do Sol","Coelho Vera Cruz","Pita Canhas","Vieira da Luz Canhas","Silva Gaspar Canhas"]:
    p=1;n=0
    while p<=6:
        d=get(q,p);n+=len(d['Items'])
        for i in d['Items']:
            if i['ID'] in seen:continue
            seen.add(i['ID'])
            t=i.get('UnitTitle') or ''; s=' '.join(str(i.get(k) or '') for k in('Note','ScopeContent','UnitDateNotes')).replace('\n',' ')
            if not S.search(t):continue
            if (i.get('UnitDateInitial') or '9')[:4]>'1920':continue
            if re.search(r'militar|soldad|guerra|padre|alferes|capit|sargent|professor|c[oó]nego|cabo ',t+s,re.I):
                print('-',i['ID'],i['UnitDateInitial'],i['CompleteUnitId'],t[:170],'||',s[:520])
        if not d['Items'] or n>=d['Total']:break
        p+=1
    print('##',q,'total',d['Total'],'read',n,flush=True)
