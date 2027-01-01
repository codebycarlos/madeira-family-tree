import sqlite3,subprocess,sys
db=sqlite3.connect('file:records.db?mode=ro',uri=True)
def f(b): return b.split(', f. ')[1].strip()
for i in sys.argv[1:]:
    t,b=db.execute('select title,book from r where id=?',(i,)).fetchone()
    s=f(b); v=' v.º' in s; n=int(s.split()[0])
    w=f"Liv. 495, f. {n+1}"+(' v.º' if v else '')
    r=db.execute('select id from r where book=? and images is not null limit 1',(w,)).fetchone()
    print(i,t,b,'->',w,r,flush=True)
    if r: print(subprocess.run(['./img.py',str(r[0])],capture_output=True,text=True).stdout,flush=True)
