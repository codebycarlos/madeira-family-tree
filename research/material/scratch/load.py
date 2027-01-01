import glob,re,os
P={}
for f in glob.glob('/Users/carlossalazar/Code/familia-vieira/people/*.md'):
    t=open(f).read(); parts=t.split('---')
    if not t.startswith('---'): continue
    d={}
    for l in parts[1].strip().split('\n'):
        k,_,v=l.partition(':'); d[k.strip()]=v.strip()
    d['body']='---'.join(parts[2:]); P[d['id']]=d
