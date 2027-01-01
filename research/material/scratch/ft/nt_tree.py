import glob,re
for f in sorted(glob.glob('/Users/carlossalazar/Code/familia-vieira/people/*.md')):
    p=open(f).read().split('\n---')
    if len(p)<2: continue
    g=lambda k:(re.search('^'+k+': (.*)$',p[0],re.M) or [0,''])[1]
    a,b=g('id'),g('spouse')
    if b and b<a: continue
    print(a,'+',b,'|',g('weakest_link'),'|',('' if g('father')!='unknown' else 'noparents'))
