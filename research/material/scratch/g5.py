import re,glob
t=open(glob.glob('js/main*.js')[0],encoding='utf8').read()
for p in [r'getUrlDissemination\(',r'getUrlThumb',r'storagerecord\?',r'recordType']:
    for m in list(re.finditer(p,t))[:6]: print('>',t[max(0,m.start()-200):m.end()+160].replace('\n',' '))
