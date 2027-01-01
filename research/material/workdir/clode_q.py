import json,subprocess,sys,urllib.parse
B={'C':('ia801407.us.archive.org','/19/items/','document.onl_luiz-peter-clode-registo-genealogico-de-familias-que-passaram-a-madeira'),
'N':('ia801907.us.archive.org','/6/items/','pdfcoffee.com_henrique-henriques-de-noronha-nobiliario-da-ilha-de-madeira-1700-pdf-free')}
for q in sys.argv[1:]:
  for k,(h,p,i) in B.items():
    u=f'https://{h}/fulltext/inside.php?'+urllib.parse.urlencode({'item_id':i,'doc':i,'path':p+i,'q':q})
    r=subprocess.run(['./fetch.py',u],capture_output=True,timeout=60)
    print(f'##### {k} {q}',r.stderr.decode()[-200:])
    try:m=json.loads(r.stdout).get('matches',[])
    except Exception as e:print('bad',r.stdout[:200]);continue
    print(len(m))
    for x in m[:25]:print(' p',x['par'][0].get('page'),'|',x['text'][:700].replace('\n',' '))
