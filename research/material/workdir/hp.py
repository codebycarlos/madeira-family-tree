import am,sqlite3
db=sqlite3.connect('ps.db')
db.execute('create table if not exists r(id integer primary key,ref text,date text,title text,notes text,book text,images int,src text)')
page=1;seen=0
import urllib.parse,json
while True:
    d=json.loads(am.get(am.B+'/descriptions/search?'+urllib.parse.urlencode({'page':page,'perPage':200,'filter.CompleteUnitId.Like':'PT/ABM/PPTS03/002/*','filter.UnitDateInitial.LessThan':'1845-01-01'})))
    for i in d['Items']:
        i=i.get('Item',i);db.execute('insert or replace into r values(?,?,?,?,?,?,?,?)',(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),i.get('ScopeContent'),i.get('PhysLoc'),int(bool(i.get('HasDigitalRepresentation'))),'pds-marriage'))
    db.commit();seen+=len(d['Items'])
    if not d['Items'] or seen>=d['Total']:break
    page+=1
print(seen,d['Total'])
