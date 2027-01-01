from ino import *
i=sys.argv[1]; fs=json.load(open(f'crop_i/book{i}.json'))
for n in map(int,sys.argv[2:]):
    p=f'crop_i/{i}-{n:03d}.jpg'; get(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':fs[n]['DisseminationURL']}),p); print(p,fs[n]['Name'],flush=True)
