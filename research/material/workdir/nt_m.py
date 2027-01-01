import json,subprocess,urllib.parse,re,unicodedata,glob
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search?'
d=json.load(open('nt.json'))
def add(ref,maxp):
  p=1
  while p<=maxp:
    o=subprocess.run(['./fetch.py',B+urllib.parse.urlencode({'page':p,'perPage':200,'filter.CompleteUnitId.Like':ref})],capture_output=True,text=True)
    if o.returncode: print(o.stderr);break
    j=json.loads(o.stdout)
    for i in j['Items']:
      i=i.get('Item',i); d[str(i['ID'])]=[i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitDateFinal'),i.get('UnitTitle'),i.get('ScopeContent') or '',bool(i.get('HasDigitalRepresentation'))]
    if p*200>=j['Total']: break
    p+=1
  print(ref,j['Total'])
add('PT/ABM/JRC/B/036/0135/*',4)
for n in ('0085','0086','0087','0088','0089','0090','0091'): add(f'PT/ABM/JRC/B/036/{n}/*',1)
json.dump(d,open('nt2.json','w'),ensure_ascii=False)
def n(s):
  s=''.join(c for c in unicodedata.normalize('NFD',(s or '').lower()) if unicodedata.category(c)!='Mn').replace('pitta','pita').replace('pelonia','apolonia').replace('polonia','apolonia').replace('aapolonia','apolonia').replace('enes','anes').replace('eanes','anes')
  return re.sub(r'[^a-z ]',' ',s)
def key(name): # first name + last surname-ish tokens
  t=[w for w in n(name).split() if w not in('de','da','do','dos','das','o','a','e','or')]; return t
P={}
for f in glob.glob('/Users/carlossalazar/Code/familia-vieira/people/*.md'):
  t=open(f).read(); g=lambda k:(re.search('^'+k+': (.*)$',t,re.M) or [0,''])[1]
  P[g('id')]=(g('name'),g('spouse'))
def has(T,name):
  k=key(name)
  if len(k)<2: return False
  return re.search(r'\b'+k[0]+r'( \w+){0,3}? '+k[1]+r'\b',T) is not None
seen=set()
for a,(na,sp) in sorted(P.items()):
  if sp in P and (sp,a) not in seen:
    seen.add((a,sp))
    for i,v in d.items():
      if (v[1] or '0')[:4]>'1850': continue
      T=n(v[3]+' '+v[4])
      if has(T,na) and has(T,P[sp][0]): print(a,'+',sp,'=>',i,v[1],v[2],v[3][:150],'|',v[4][:160].replace('\n',' '))
