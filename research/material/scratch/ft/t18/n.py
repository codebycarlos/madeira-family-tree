import json
for y in range(1911,1921):
    j=json.load(open(f'do{y}.json'))
    names=[f['Name'] if 'Name' in f else f.get('FileName') for x in j for f in x['Files']]
    print(y,len(names),[n for n in names if n and n.startswith('i')])
    if y==1911: print(json.dumps(j[0]['Files'][0])[:1500])
