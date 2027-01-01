import re
s=open('js/main.1963d85a09bcf7b4ba98.bundle.js',encoding='utf8').read()
for p,b,a,n in [(r'"/(representation|file|dissemination|digital|viewer)[^"]*"',120,220,25),(r':contains|CONTAINS|_contains|:like|startIndex|"start"|"rows"|"limit"|"take"|"skip"',150,250,12),(r'"RootParent[^"]*"|"UnitTitle[=:~][^"]*"|"Parent[=:][^"]*"',120,200,10)]:
    ms=list(re.finditer(p,s)); print('\n#####',p,len(ms))
    for m in ms[:n]: print('>>',s[max(0,m.start()-b):m.end()+a].replace('\n',' '))
