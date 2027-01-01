import sys,json,time,urllib.request,os,subprocess
S=os.path.dirname(os.path.abspath(__file__))
def get(u):
    time.sleep(2)
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research'}),timeout=60).read()
A='https://arquivo-abm.madeira.gov.pt/api'
def listing(b):
    f=f'{S}/{b}.json'
    if not os.path.exists(f): open(f,'wb').write(get(f'{A}/descriptions/{b}/digitalobjects'))
    return json.load(open(f))
def page(b,o):
    f=f'{S}/{b}-{o["Name"]}'
    if not os.path.exists(f):
        open(f,'wb').write(get(f'{A}/storage/storageobject?objectId='+urllib.request.quote(o['DisseminationURL'],safe='')))
    return f
b=sys.argv[1]; l=listing(b)
l=[f for e in l for f in e['Files']]
l=sorted(l,key=lambda o:o['Name'])
if len(sys.argv)==2: print(len(l),[o['Name'] for o in l][:8],[o['Name'] for o in l][-4:]); sys.exit()
a,z=int(sys.argv[2]),int(sys.argv[3])
fs=[page(b,o) for o in l[a-1:z]]
for i in range(0,len(fs),6):
    out=f'{S}/m-{b}-{a+i:03d}.jpg'
    args=['magick']
    for f in fs[i:i+6]: args+=['(',f,'-resize','1000x','-crop','265x1460+0+0','+repage','-bordercolor','red','-border','2',')']
    subprocess.run(args+['+append',out],check=True); print(out)
