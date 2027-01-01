import pickle,os,re,json,hashlib,sqlite3,collections
imgs,text,vault,key=pickle.load(open('/private/tmp/claude-501/s/941281921152/scratchpad/scanmap.pkl','rb'))
ids=set()
for db in('records.db','ps.db'):
    ids|={r[0] for r in sqlite3.connect('file:'+db+'?mode=ro',uri=True).execute('select id from r')}
for p in text:
    ids|=set(map(int,re.findall(r'(?<!\d)\d{3,7}(?!\d)',p)))
    if not p.endswith('.db') and os.path.getsize(p)<5e7: ids|=set(map(int,re.findall(r'(?<![\dA-Za-z])\d{3,7}(?![\dA-Za-z])',open(p,encoding='utf-8',errors='ignore').read())))
for v in imgs.values():
    for p in v: ids|=set(map(int,re.findall(r'(?<!\d)\d{3,7}(?!\d)',p)))
B='https://arquivo-abm.madeira.gov.pt/api/descriptions/'
do={};desc={}
for i in ids:
    for suf,d in(('/digitalobjects',do),('',desc)):
        h=hashlib.sha1(f'{B}{i}{suf}'.encode()).hexdigest()
        if os.path.exists('cache/'+h): d['cache/'+h]=i
print('ids',len(ids),'do',len(do),'desc',len(desc))
# name lookup + record by vault id
name={};owner={}
def walk(o,i):
    if isinstance(o,dict):
        u=o.get('DisseminationURL')
        if u:
            name[u]=o.get('Name')
            if i: owner.setdefault(u,set()).add(i)
        for x in o.values(): walk(x,i)
    elif isinstance(o,list):
        for x in o: walk(x,i)
un=0
for p in text:
    try:j=json.load(open(p,encoding='utf-8'))
    except Exception:continue
    i=do.get(p)
    if i is None and 'vault://DISS' in open(p,encoding='utf-8').read():
        m=re.search(r'(?<!\d)(\d{3,7})(?!\d)',os.path.basename(p)); 
        if m and not p.startswith('cache'): i=int(m[1])
        else: un+=1;print('noid',p)
    walk(j,i)
c=0;miss=[]
for v in imgs.values():
    for p in v:
        if p.startswith('cache/'):
            u=key[p[6:]]
            if owner.get(u): c+=1
            else: miss.append((p,v[1:],name.get(u)))
print('cache with owner',c,'missing',len(miss),miss[:10],'unknown json',un)
nc=[v[0] for v in imgs.values() if not any(p.startswith('cache/') for p in v)]
pat=collections.defaultdict(list)
for p in nc: pat[os.path.dirname(p)+'/'+re.sub(r'\d+','N',os.path.basename(p))].append(p)
for k,v in sorted(pat.items(),key=lambda x:-len(x[1])): print(len(v),round(sum(map(os.path.getsize,v))/1e6,1),k,v[:2])
pickle.dump((do,desc,name,owner,nc),open('/private/tmp/claude-501/s/941281921152/scratchpad/scanmap2.pkl','wb'))
