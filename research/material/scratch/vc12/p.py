import sys,json,time,urllib.parse,urllib.request
D='/private/tmp/claude-501/s/941281921152/scratchpad/vc12'
B='https://arquivo-abm.madeira.gov.pt/api/storage/storageobject?'
f=json.load(open(f'{D}/book{sys.argv[1]}.json'))
for n in map(int,sys.argv[2:]):
    time.sleep(3)
    a=f[n]; p=f'{D}/img/b{sys.argv[1]}-{n:04d}.jpg'
    open(p,'wb').write(urllib.request.urlopen(urllib.request.Request(B+urllib.parse.urlencode({'objectId':a['DisseminationURL']}),headers={'User-Agent':'family-history-research'}),timeout=90).read())
    print(p,a['Name'])
