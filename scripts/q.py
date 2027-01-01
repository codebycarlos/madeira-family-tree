#!/usr/bin/env python3
"""q.py 'term' 'term' ...  [--src=canhas-marriage] : entries containing every term (accent/case-insensitive)."""
import sqlite3,sys,unicodedata,os
def n(s): return ''.join(c for c in unicodedata.normalize('NFD',(s or '').lower()) if unicodedata.category(c)!='Mn').replace('pitta','pita').replace('-',' ')
db=sqlite3.connect('file:'+os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/research/records.db?mode=ro',uri=True)
src=[a[6:] for a in sys.argv[1:] if a.startswith('--src=')]
terms=[n(a) for a in sys.argv[1:] if not a.startswith('--')]
out=[r for r in db.execute('select * from r order by date') if (not src or r[7]==src[0]) and all(t in n(r[3]+' '+(r[4] or '')) for t in terms)]
print(len(out),'hits')
for i,ref,date,title,notes,book,im,s in out[:80]: print(i,date,title,'|',(notes or '')[:400].replace('\n',' '),'|',book,'img' if im else '')
