import json,sys,time,fcntl,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def get(url):
    with open('/private/tmp/claude-501/s/941281921152/scratchpad/polite2.lock','a+') as l:
        fcntl.flock(l,fcntl.LOCK_EX); l.seek(0); t=float(l.read() or 0)
        time.sleep(max(0,t+2.2-time.time()))
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'family-history-research'}),timeout=90))
        finally: l.seek(0); l.truncate(); l.write(str(time.time()))
def search(words,ref=None,page=1):
    q={'page':page,'perPage':100,'filter.*.ContainsAllWords':words}
    if ref: q['filter.CompleteUnitId.Like']=ref
    return get(B+'/descriptions/search?'+urllib.parse.urlencode(q))
if __name__=='__main__':
    ref=sys.argv[1] or None
    for w in sys.argv[2:]:
        try: j=search(w,ref)
        except Exception as e: print('ERR',w,e); continue
        print('==',w,j['Total'])
        for i in j['Items']:
            i=i.get('Item',i); r=i.get('CompleteUnitId') or ''
            y=str(i.get('UnitDateInitial'))[:4]
            if 'PPTS' in r or 'GCFUN' in r or '/PRQ' in r or (y.isdigit() and (y>'1895' or y<'1815')): continue
            print(i['ID'],r,y,i.get('UnitTitle'),'|',(i.get('ScopeContent') or '')[:200].replace('\n',' '),i.get('HasDigitalRepresentation'))
