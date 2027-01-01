import json,sys,time,urllib.request,urllib.parse
exec(open('/private/tmp/claude-501/s/941281921152/scratchpad/get24.py').read().split('for i in sys.argv')[0])
p=json.loads(g(f'{B}/descriptions/159536'))['Parent']
d=json.loads(g(f'{B}/descriptions/{p}/digitalobjects'))
fs={x['Name']:x for o in d for x in o['Files']}
x=fs['PT-ABM-PPTS01-1-3917_043v.jpg']
open(out+'/159536-2.jpg','wb').write(g(B+'/storage/storageobject?'+urllib.parse.urlencode({'objectId':x['DisseminationURL']})))
