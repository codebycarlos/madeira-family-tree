import json,time,urllib.request,urllib.parse
exec(open(__file__.replace('av4','av')).read().split("S='STAR")[0])
for t in ('passageiros','passaportes','emigrantes'):
    q(UnitTitle__ContainsAllWords=t,UnitDateInitial__GreaterThan='1957')
