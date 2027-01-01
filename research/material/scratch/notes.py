import glob,re,os
for f in sorted(glob.glob('people/*.md')):
    t=open(f).read()
    if not t.startswith('---') or re.search(r'living: (unknown|yes)',t): continue
    n=t.split('## Notes')
    head=t.split('---')[1]
    if len(n)>1: print('@@',os.path.basename(f)[:-3],'\n'+n[1].strip())
