import os,hashlib,json,re,collections,urllib.parse,pickle
imgs={};text=[]
for d,_,fs in os.walk('.'):
    if '__pycache__' in d: continue
    for f in fs:
        p=os.path.join(d,f)[2:]
        b=open(p,'rb').read(16)
        if b[:3]==b'\xff\xd8\xff' or b[:4]==b'\x89PNG':
            h=hashlib.sha1(open(p,'rb').read()).hexdigest(); imgs.setdefault(h,[]).append(p)
        else: text.append(p)
n=sum(len(v) for v in imgs.values())
sz=lambda ps:sum(os.path.getsize(p) for p in ps)
uniq=[v[0] for v in imgs.values()]
print('images',n,'unique',len(imgs),sz(uniq)/1e6,'MB; max',max(map(os.path.getsize,uniq)))
c=[v for v in imgs.values() if any(p.startswith('cache/') for p in v)]
nc=[v for v in imgs.values() if not any(p.startswith('cache/') for p in v)]
print('from cache',len(c),sz([v[0] for v in c])/1e6,'non-cache',len(nc),sz([v[0] for v in nc])/1e6)
print(collections.Counter(os.path.dirname(v[0]) for v in nc))
# vault ids in all json
vault={}
for p in text:
    if os.path.getsize(p)>5e7: continue
    t=open(p,encoding='utf-8',errors='ignore').read()
    for m in set(re.findall(r'vault://[^"\\\s]+',t)): vault.setdefault(m,set()).add(p)
print('vault',len(vault)); print(list(vault)[:4])
B='https://arquivo-abm.madeira.gov.pt/api'
key={}
for v in vault:
    for u in (B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v}),B+'/storage/storageobject?objectId='+v,B+'/storage/storageobject?objectId='+urllib.parse.quote(v),B+'/storage/storageobject?objectId='+urllib.parse.quote(v,safe=':/')): key[hashlib.sha1(u.encode()).hexdigest()]=v
hit=[v for v in c if any(p[6:] in key for p in v if p.startswith('cache/'))]
print('cache imgs mapped',len(hit))
print([v for v in c if v not in hit][:8]); print(nc[:15])
pickle.dump((imgs,text,vault,key),open('/private/tmp/claude-501/s/941281921152/scratchpad/scanmap.pkl','wb'))
