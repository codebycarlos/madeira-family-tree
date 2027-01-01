import sys,json,time,urllib.parse
sys.path.insert(0,'/private/tmp/claude-501/s/941281921152/scratchpad/ft')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
def files(b):
    d=json.loads(fetch(f'{B}/descriptions/{b}/digitalobjects'))
    return {x['Name']:x for o in d for x in o['Files']}
if __name__=='__main__':
    for b in [42937,42938,6000,5999,42939,6002,42940,6001,6003,5998,6005,5994]:
        n=sorted(files(b)); print(b,len(n),n[:4],n[-6:]); time.sleep(2)
