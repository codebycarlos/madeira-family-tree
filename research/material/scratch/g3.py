import re,glob
t=''.join(open(f,encoding='utf8').read() for f in glob.glob('js/main*.js'))
print(sorted(set(re.findall(r'filter\.[A-Za-z0-9_.%]+',t)))[:60])
print(sorted(set(re.findall(r'"(/(?:descriptions|digitalitem|digitalitems|representation|media|search|file|authorities)[^"]*)"',t))))
for p in [r'\.EQUAL|Contains"|CONTAINS',r'"/representation/"',r'"/digitalitem/"']:
    for m in list(re.finditer(p,t))[:5]: print(' >',p,t[max(0,m.start()-150):m.end()+250].replace('\n',' '))
