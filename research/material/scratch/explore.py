import re,json,pathlib,collections
P=pathlib.Path('/Users/carlossalazar/Code/familia-vieira/visuals/tree.html').read_text()
D=json.loads(re.search(r'const DATA = (.*);\n',P)[1])
people=D['people']
print(len(people))
print([ (k,v['n']) for k,v in people.items() if re.search(r'[\[\]?"()]',v['n'])])
keys=collections.Counter(k for v in people.values() for k in v); print(keys)
for k in ['mp','b','c','m','d']:
    vals=collections.Counter(v[k] for v in people.values() if k in v); print(k,len(vals),list(vals)[:8])
    print(k,[x for x in vals if not re.fullmatch(r'(about )?\d{4}( \(probably\))?',x)][:30])
for i in ['de-braga-parent-m1596','constructor','augusta-vieira-cha-cha','maria-mother-of-manuel-de-amil','manuel-de-amil-m1693','gaspar-afonso-parent-m1604','manuel-nunes-barbeiro-m1684','antonia-pita-1903','isabel-da-silva-mother-of-maria-1869']:
    print(i, people.get(i))
# mr vs parent records
print('---')
def show(i,d=0):
    if d>4 or i not in people: return
    print('  '*d, i, people[i]['n'])
    for p,g,r in people[i]['p']:
        print('  '*d,'  ',r,g); show(p,d+1)
show('augusta-vieira-cha-cha')
print([k for k,v in people.items() if 'h' in v and not v['p']][:5])
