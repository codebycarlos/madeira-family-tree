import json,sys,time
sys.path.insert(0,'..')
from fetch import fetch
B='https://arquivo-abm.madeira.gov.pt/api'
ids={1911:63335,1912:63289,1913:63290,1914:63291,1915:63292,1916:63293,1917:63294,1918:63295,1919:63296,1920:63297}
for y,i in ids.items():
    time.sleep(2)
    d=json.loads(fetch(f'{B}/descriptions/{i}/digitalobjects'))
    json.dump(d,open(f'{y}.json','w'))
