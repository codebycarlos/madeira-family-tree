"""coelho_book.py BOOKID N... : save image N of a parent book, 6s apart, same endpoint as img.py"""
import json,sys,os,re,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api';S='/private/tmp/claude-501/s/941281921152/scratchpad/'
def get(u): time.sleep(6); return urllib.request.urlopen(u,timeout=90).read()
b=sys.argv[1];c=f'{S}coelho-{b}.json'
if not os.path.exists(c): open(c,'wb').write(get(f'{B}/descriptions/{b}/digitalobjects'))
v=list(dict.fromkeys(re.findall(r'vault://DISSEMINATION[^"]+',open(c).read())))
print(len(v))
for n in map(int,sys.argv[2:]):
    p=f'{S}ft/img/book{b}-{n:03}.jpg'
    if not os.path.exists(p): open(p,'wb').write(get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':v[n-1]})))
    print(p)
