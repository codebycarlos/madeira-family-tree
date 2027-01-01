import json
for y in range(1911,1921):
    l=[f for r in json.load(open(f'{y}.json')) for f in r['Files']]
    names=sorted(f['Name'] for f in l)
    print(y,len(names),[n for n in names if n[0]=='i'],names[:4],names[-3:])
