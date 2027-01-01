import glob,os,re
for f in sorted(glob.glob('people/*.md')):
    t=open(f).read(); h=dict(re.findall(r'^(\w+): *(.*)$',t.split('---')[1] if t.startswith('---') else t[:900],re.M))
    print('|'.join([h.get('id',''),h.get('name',''),h.get('father','')+':'+h.get('father_grade',''),h.get('mother','')+':'+h.get('mother_grade',''),h.get('parent_records',''),h.get('marriage_record',''),h.get('weakest_link','')]))
