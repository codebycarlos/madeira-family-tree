import re,glob
t=''.join(open(f,encoding='utf8').read() for f in glob.glob('js/*.js') if 'messages' not in f)
for p,k in [(r'\$filter|\$top|\$skip|\$orderby',6),(r'"(?:skip|take|top|limit|offset|pageSize|page|orderBy|filters?)=',6),(r'"[?&][A-Za-z]+="',25),(r'\.get\("?[^)]{0,60}',25),(r'/descriptions\?',5),(r'/search\?',6),(r'fetch\(',4),(r'\.concat\([a-z.]+,"/',10)]:
    ms=list(re.finditer(p,t)); print('#####',p,len(ms)); last=-999;n=0
    for m in ms:
        if m.start()-last<200: continue
        print(' >',t[max(0,m.start()-130):m.end()+170].replace('\n',' ')); last=m.start(); n+=1
        if n==k: break
