import pickle,os,re,json,hashlib,sqlite3,collections,shutil
S='/private/tmp/claude-501/s/941281921152/scratchpad/'; os.chdir(S+'ft')
R='/Users/carlossalazar/Code/familia-vieira/research/'
imgs,text,vault,key=pickle.load(open(S+'scanmap.pkl','rb')); do,desc,name,owner,nc=pickle.load(open(S+'scanmap2.pkl','rb')); u,hit,rest=pickle.load(open(S+'scan3.pkl','rb'))
v5={v.rsplit('/',1)[-1]:v for v in vault if 'DISSEM' in v}
md=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest().upper()
info={}
for db in('ps.db','records.db'):
    for i,ref,d,t in sqlite3.connect('file:'+db+'?mode=ro',uri=True).execute('select id,ref,date,title from r'): info[i]=(ref,(d or '')[:10],t)
def w(o):
    if isinstance(o,dict):
        if o.get('UnitTitle') and isinstance(o.get('ID'),int): info.setdefault(o['ID'],(o.get('CompleteUnitId'),str(o.get('UnitDateInitial') or '')[:10],o['UnitTitle']))
        for x in o.values(): w(x)
    elif isinstance(o,list):
        for x in o: w(x)
for p in text:
    if p in do: continue
    try: w(json.load(open(p,encoding='utf-8')))
    except Exception: pass
clean=lambda s:re.sub(r'\s+',' ',str(s or ''))
# scans
keep=re.compile(r'^img/(?:b|B|book|vf-|isabel-|pdsb-|simao-|amil-|)?-?(\d{4,7})-(\d+v?)(?:\.jpg)?$')
rows=[];used=set();other=[];tot=0
for v in imgs.values():
    p=v[0]; m=md(p); url=v5.get(m); names=[x for x in v if not x.startswith('cache/')]
    if url and owner.get(url):
        ow=sorted(owner[url]); rec=ow[0]; page=name.get(url) or m; how='archive file list'
        # prefer the id a working file name used
        for x in names:
            for n in re.findall(r'\d{4,7}',os.path.basename(x)):
                if int(n) in ow: rec=int(n)
    elif url: ow=[];rec=None;page=name.get(url) or m;how='archive file list, record unknown'
    else:
        k=next((keep.match(x) for x in v if keep.match(x)),None)
        if not k: other.append(p); continue
        rec=int(k[1]);ow=[rec];page='image-'+k[2];how='working file name'
    if rec is None:
        k=next((re.search(r'(?<!\d)(\d{5,7})(?!\d)',x) for x in names if re.search(r'(?<!\d)(\d{5,7})(?!\d)',x)),None)
        if k: rec=int(k[1]);ow=[rec];how='page from archive list, record from working file name'
    ext='.png' if open(p,'rb').read(4)==b'\x89PNG' else '.jpg'
    page=re.sub(r'[^\w.-]','_',re.sub(r'\.(jpe?g|png|tiff?)$','',page,flags=re.I))
    f=f'{rec or "unknown"}/{page}{ext}';n=2
    while f in used: f=f'{rec or "unknown"}/{page}_{n}{ext}';n+=1
    used.add(f); os.makedirs(R+'scans/'+os.path.dirname(f),exist_ok=True); shutil.copyfile(p,R+'scans/'+f); tot+=os.path.getsize(p)
    i=info.get(rec,('','',''))
    rows.append((f,rec or '',page,clean(i[1]),clean(i[2]),clean(i[0]),f'https://arquivo-abm.madeira.gov.pt/descriptions/{rec}' if rec else '',' '.join(str(x) for x in ow if x!=rec),how,' '.join(names)))
rows.sort(key=lambda r:(r[1] or 0,r[0]))
with open(R+'scans/index.tsv','w',encoding='utf-8') as f:
    f.write('file\trecord_id\tpage\trecord_date\trecord_title\treference\trecord_url\talso_served_under\thow_identified\tworking_names\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
print('scans',len(rows),tot/1e6,'MB records',len({r[1] for r in rows}),'unknown',sum(not r[1] for r in rows),'untitled',len({r[1] for r in rows if not r[4]}),collections.Counter(r[8] for r in rows))
print('left out crops',len(other),sum(map(os.path.getsize,other))/1e6, [x for x in other if x.startswith('img/')][:60])
# text
M=R+'material/'
FAM={2676207,732579,729670}; dropped=[0]
def recent(o): 
    o=o.get('Item',o) if isinstance(o,dict) else {}
    d=str(o.get('UnitDateInitial') or '')[:4]
    return '/CRC' in str(o.get('CompleteUnitId')) and d.isdigit() and int(d)>=1926 and o.get('ID') not in FAM
def prune(o):
    if isinstance(o,list):
        k=[prune(x) for x in o if not recent(x)]; dropped[0]+=len(o)-len(k); return k
    if isinstance(o,dict): return {a:prune(b) for a,b in o.items()}
    return o
def scrub(t): return re.sub(r'[\w.]+@gmail\.com','[email removed]',re.sub(r';jsessionid=\w+','',t))
idx=[];skipped=[]
def put(rel,t):
    os.makedirs(os.path.dirname(M+rel),exist_ok=True); open(M+rel,'w',encoding='utf-8').write(t)
for p in u:
    b=open(p,'rb').read()
    if p.endswith('.db'):
        if p=='ps.db': os.makedirs(M,exist_ok=True); shutil.copyfile(p,M+'ps.db')
        continue
    base=os.path.basename(p)
    if p.endswith('.md') and '/' not in p and not base.startswith('BRIEF'):
        if not os.path.exists(R+'reports/'+base): shutil.copyfile(p,R+'reports/'+base); print('report added',base)
        continue
    if not b.strip() or b[:4]==b'%PDF' or b'\0' in b[:1000]: skipped.append((p,len(b),b[:20])); continue
    t=b.decode('utf-8','replace')
    if 'webpackChunk' in t[:300] or p.endswith('.lock') or (p.startswith('cache/') and t.lstrip()[:1] not in '{[<' and len(t)<60): skipped.append((p,len(b),t[:30])); continue
    if '<html' in t[:300] and p.startswith('cache/') and 'webpack' in t: skipped.append((p,len(b),t[:30])); continue
    j=None
    if t.lstrip()[:1] in '{[':
        try: j=json.loads(t)
        except Exception: pass
    if j is not None:
        n=dropped[0]; j2=prune(j)
        if isinstance(j2,dict) and recent(j2): skipped.append((p,len(b),'recent civil')); continue
        if dropped[0]!=n: t=json.dumps(j2,ensure_ascii=False)
    else:
        L=t.split('\n') ; out=[];sk=False
        for l in L:
            m=re.match(r'(\d+) PT/ABM/(\S+) (\d{4})',l)
            if m: sk=m[2].startswith('CRC') and int(m[3])>=1926 and int(m[1]) not in FAM; dropped[0]+=sk
            elif re.match(r'(##|==)',l): sk=False
            if not sk: out.append(l)
        t='\n'.join(out)
    t=scrub(t)
    if not p.startswith('cache/'):
        put('workdir/'+p,t); continue
    h=p[6:]; tt=''
    if p in do: rel=f'page-lists/{do[p]}.json';kind='page list';tt=clean(info.get(do[p],('','',''))[2])
    elif p in desc: rel=f'records/{desc[p]}.json';kind='record';tt=clean(info.get(desc[p],('','',''))[2])
    elif isinstance(j,dict) and 'Items' in j: rel=f'searches/{h}.json';kind='archive search';tt=f"{j.get('Total')} results: "+' | '.join(clean((i.get('Item',i)).get('UnitTitle')) for i in j2['Items'][:4])
    elif isinstance(j,dict) and 'results' in j: rel=f'torre-do-tombo/{h}.json';kind='Torre do Tombo';tt=' | '.join(clean(x.get('title') or x.get('name') or x.get('unitTitle')) for x in j['results'][:4] if isinstance(x,dict))
    elif isinstance(j,dict) and 'ia' in j: rel=f'printed-books/{h}.json';kind='book search';tt=f"{j.get('ia')} q={j.get('q')} matches={len(j.get('matches') or [])}"
    else: rel=f'other/{h}'+('.json' if j is not None else '.html' if '<html' in t[:500].lower() else '.txt');kind='other';tt=clean(t[:140])
    put('responses/'+rel,t); idx.append((rel,kind,h,tt[:400]))
idx.sort()
with open(M+'responses/index.tsv','w',encoding='utf-8') as f:
    f.write('file\tkind\turl_sha1\tcontents\n'); [f.write('\t'.join(r)+'\n') for r in idx]
print(collections.Counter(r[1] for r in idx),'recent civil rows dropped',dropped[0]); print('skipped',len(skipped),skipped[:40])
