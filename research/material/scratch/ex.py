import re
s=open('js/main.1963d85a09bcf7b4ba98.bundle.js',encoding='utf8').read()
for p in [r'ARCHEEVO_API_BASE_URL',r'ARCHEEVO_ANONYMOUS_USERNAME',r'webreader',r'[Ff]ulltext',r'Authorization',r'recaptcha|captcha',r'/search']:
    ms=list(re.finditer(p,s)); print('\n#####',p,len(ms))
    for m in ms[:6]: print('>>',s[max(0,m.start()-250):m.end()+350].replace('\n',' '))
print('\n##### paths')
print(sorted(set(re.findall(r'["`](/?(?:v\d+/)?[a-z][A-Za-z\-]*/[A-Za-z0-9\-_/${}.()?=&]{2,90})["`]',s)))[:300])
