#!/usr/bin/env python3
"""harvest.py : fill research/records.db from the archive searches listed in family.json."""
import json,os,sqlite3,time,urllib.request,urllib.parse,sys
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B='https://arquivo-abm.madeira.gov.pt/api/descriptions/search'
db=sqlite3.connect(D+'/research/records.db')
db.execute('create table if not exists r(id integer primary key,ref text,date text,title text,notes text,book text,images int,src text)')
def run(src,flt):
    page,seen=1,0
    while True:
        u=B+'?'+urllib.parse.urlencode(dict(page=page,perPage=200,**flt))
        for t in range(4):
            try: j=json.load(urllib.request.urlopen(u,timeout=90)); break
            except Exception as e:
                print('retry',e,flush=True); time.sleep(10*(t+1))
        else: sys.exit('failed '+u)
        items=[i.get('Item',i) for i in j['Items']]
        for i in items:
            db.execute('insert or replace into r values(?,?,?,?,?,?,?,?)',(i['ID'],i.get('CompleteUnitId'),i.get('UnitDateInitial'),i.get('UnitTitle'),i.get('ScopeContent'),i.get('PhysLoc'),int(bool(i.get('HasDigitalRepresentation'))),src))
        db.commit(); seen+=len(items)
        if not items or seen>=j['Total']: break
        page+=1; time.sleep(1.2)
    print(src,seen,'of',j['Total'],flush=True)
for h in json.load(open(D+'/family.json'))['harvest']: run(h['source'],h['filters'])
