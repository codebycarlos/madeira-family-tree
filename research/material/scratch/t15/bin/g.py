import sys,time,urllib.parse
sys.path.insert(0,'bin'); from b import *
def get(book,i):
    fs=files(book); n=sorted(fs)[i] if i<0 else '%04d.jpg'%i
    p=f'img/{book}-{n}'
    import os
    if not os.path.exists(p):
        time.sleep(2); open(p,'wb').write(fetch(f'{B}/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']})))
    return p
