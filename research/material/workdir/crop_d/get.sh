#!/bin/zsh
# get.sh ID... : entry scans through fetch.py
cd /private/tmp/claude-501/s/941281921152/scratchpad/ft
B=https://arquivo-abm.madeira.gov.pt/api
for i in $@; do
 ./fetch.py $B/descriptions/$i/digitalobjects | python3 -c "
import json,sys,urllib.parse
def w(o):
    if isinstance(o,dict):
        if o.get('DisseminationURL') and o.get('Name'): yield o['Name'],o['DisseminationURL']
        for v in o.values(): yield from w(v)
    elif isinstance(o,list):
        for v in o: yield from w(v)
for n,u in dict(w(json.load(sys.stdin))).items(): print(n,urllib.parse.quote(u,safe=''))" | head -3 | while read n u; do ./fetch.py "$B/storage/storageobject?objectId=$u" crop_d/$i-$n && echo crop_d/$i-$n; done
done
