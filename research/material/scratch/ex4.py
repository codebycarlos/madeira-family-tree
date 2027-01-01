import re
s=open('js/main.1963d85a09bcf7b4ba98.bundle.js',encoding='utf8').read()
for p,b,a,n in [(r'descriptions\?|/search\?q|\?query=|filter=',100,200,12),(r'"(contains|equals|startswith|CONTAINS|EQUALS|LIKE|~|=\*)"',150,250,8),(r'Service\.find\(|\.find\("[A-Z]',80,250,12),(r'encodeURIComponent\([^)]*\)\+"&',150,200,8),(r'orderBy|OrderBy|sortBy',100,180,8),(r'StartPosition|startPosition|"Start"|ItemsPerPage|perPage=|"&start|limit=',120,200,10)]:
    ms=list(re.finditer(p,s)); print('\n#####',p,len(ms))
    for m in ms[:n]: print('>>',s[max(0,m.start()-b):m.end()+a].replace('\n',' '))
