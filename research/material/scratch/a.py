import json,sys,time,urllib.request,urllib.parse
B='https://arquivo-abm.madeira.gov.pt/api'
def get(u):
    time.sleep(2.2); return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'family-history-research'}),timeout=90).read()
