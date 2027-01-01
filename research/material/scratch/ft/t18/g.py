import sys,json,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def fetch(u,out):
    time.sleep(2.5); d=urllib.request.urlopen(u,timeout=120).read(); open(out,'wb').write(d)
ids=[63335,63289,63290,63291,63292,63293,63294,63295,63296,63297]
for y,i in zip(range(1911,1921),ids):
    try: fetch(f'{B}/descriptions/{i}/digitalobjects',f'do{y}.json')
    except Exception as e: print(y,e); continue
    j=json.load(open(f'do{y}.json'))
    print(y,str(j)[:400] if y==1911 else '')
