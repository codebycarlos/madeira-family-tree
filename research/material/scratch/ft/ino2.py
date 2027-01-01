from ino import *
p=json.loads(get(f'{B}/descriptions/602546'))['Parent'];print('parent',p)
for i in (p,42092,42119,5094):
    fs=sorted(files(i),key=lambda x:x['Name']); json.dump(fs,open(f'crop_i/book{i}.json','w'))
    print(i,len(fs),[f['Name'] for f in fs][:3],[f['Name'] for f in fs][-3:],[f['Length'] for f in fs][:5],flush=True)
