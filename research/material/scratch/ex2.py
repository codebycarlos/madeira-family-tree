import re
s=open('js/main.1963d85a09bcf7b4ba98.bundle.js',encoding='utf8').read()
for p,b,a in [(r'/descriptions/search\?',300,300),(r'/descriptions/export\?',200,300),(r'pageSize|PageSize|rowsPerPage',100,200),(r'getLoggedUser"',50,500),(r'"/(representation|file)s?/?[^"]*"',80,160),(r'/dissemination|/thumbnail|iiif',100,200),(r'searchText|SearchText|"query"|CompleteUnitId=|UnitTitle=',100,200)]:
    ms=list(re.finditer(p,s)); print('\n#####',p,len(ms))
    for m in ms[:7]: print('>>',s[max(0,m.start()-b):m.end()+a].replace('\n',' '))
