#!/usr/bin/env python3
import sys,json,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def get(path,**q):
    time.sleep(2); return json.load(urllib.request.urlopen(B+path+('?'+urllib.parse.urlencode(q) if q else ''),timeout=90))
