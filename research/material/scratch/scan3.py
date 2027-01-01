import pickle,os,re,json,hashlib,collections
S='/private/tmp/claude-501/s/941281921152/scratchpad/'
imgs,text,vault,key=pickle.load(open(S+'scanmap.pkl','rb')); do,desc,name,owner,nc=pickle.load(open(S+'scanmap2.pkl','rb'))
md=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest().upper()
v5={v.rsplit('/',1)[-1]:v for v in vault if 'DISSEM' in v}
c=[p for v in imgs.values() for p in v if p.startswith('cache/')]
print('md5 test',sum(key[p[6:]].endswith(md(p)) for p in c[:200]))
hit=[p for p in nc if md(p) in v5]
print('noncache md5 hits',len(hit),sum(map(os.path.getsize,hit))/1e6)
rest=[p for p in nc if p not in set(hit)]
cnt=collections.defaultdict(list)
for p in rest: cnt[os.path.dirname(p)+'/'+re.sub(r'\d+','N',os.path.basename(p))].append(p)
for k,v in sorted(cnt.items(),key=lambda x:-len(x[1]))[:22]: print(len(v),round(sum(map(os.path.getsize,v))/1e6,1),k,v[:2])
h=collections.defaultdict(list)
for p in text: h[hashlib.sha1(open(p,'rb').read()).hexdigest()].append(p)
u=[min(v,key=lambda p:p.startswith('cache/')) for v in h.values()]
grp=collections.Counter();gn=collections.Counter()
for p in u:
    k='cache-do' if p in do else 'cache-desc' if p in desc else 'cache-other' if p.startswith('cache/') else 'loose'+os.path.splitext(p)[1]
    grp[k]+=os.path.getsize(p);gn[k]+=1
print({k:(gn[k],round(grp[k]/1e6,2)) for k in grp})
o=[p for p in u if p.startswith('cache/') and p not in do and p not in desc]
kinds=collections.Counter()
for p in o:
    t=open(p,encoding='utf-8',errors='ignore').read(200000); kinds[t[:45].replace('\n',' ')]+=1
print(kinds.most_common(25))
pats={'secret':r'(?i)(api[_-]?key|authorization|bearer |password|access_token|client_secret|sessionid|set-cookie|csrf)','jwt':r'eyJ[\w-]{20,}\.','phone':r'(?i)(telefone|telem[óo]vel|\+351|\+44|\btelef?\.)','idno':r'(?i)(bilhete de identidade|cart[ãa]o de cidad|contribuinte|\bNIF\b|\bB\. ?I\.)','email':r'[\w.-]+@[\w-]+\.[a-z]{2,}'}
for k,r in pats.items():
    c=collections.Counter();ex={}
    for p in u:
        t=open(p,encoding='utf-8',errors='ignore').read()
        for m in re.finditer(r,t): c[p]+=1; ex.setdefault(p,t[max(0,m.start()-50):m.end()+60].replace('\n',' '))
    print('##',k,len(c),[(p,n,ex[p]) for p,n in c.most_common(9)])
# recent civil
yrs=collections.Counter()
def walk(o,p):
    if isinstance(o,dict):
        d=str(o.get('UnitDateInitial') or '')[:4]
        if d.isdigit() and int(d)>=1926 and o.get('UnitTitle') and str(o.get('CompleteUnitId')).find('/CRC')>0: yrs[p]+=1
        for x in o.values(): walk(x,p)
    elif isinstance(o,list):
        for x in o: walk(x,p)
for p in u:
    if p in do: continue
    try: walk(json.load(open(p)),p)
    except Exception: pass
print('recent civil files',len(yrs),sum(yrs.values()),yrs.most_common(5))
pickle.dump((u,hit,rest),open(S+'scan3.pkl','wb'))
