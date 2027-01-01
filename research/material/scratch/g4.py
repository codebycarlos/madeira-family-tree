import re,glob
t=''.join(open(f,encoding='utf8').read() for f in glob.glob('js/main*.js'))
print(sorted(set(re.findall(r'"(/[a-z]+(?:/|\?)[A-Za-z/?=&]*)"',t)))[:150])
print(sorted(set(re.findall(r'"(/(?:digitalobjects|thumbnail|content|download|digitalitems|files|representations|tiles?|manifest|viewer|children|descendants|dissemination)[^"]{0,60})"',t))))
for p in ['digitalobject','DISSEMINATION','THUMBNAIL','ReCaptcha|recaptcha']:
    for m in list(re.finditer(p,t))[:4]: print(' >',p,t[max(0,m.start()-150):m.end()+200].replace('\n',' '))
