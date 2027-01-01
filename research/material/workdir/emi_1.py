from emi_s import *
W='filter__ALL__ContainsAllWords'
s(3,**P)
s(5,**P,filter__UnitDateInitial__GreaterThan='1910-01-01')
s(5,**P,filter__UnitDateInitial__GreaterThan='1940')
s(5,filter__UnitTitle__ContainsAllWords='passaporte',filter__UnitDateInitial__GreaterThan='1940')
s(20,filter__UnitTitle__ContainsAllWords='passaportes')
s(10,**{W:'passaporte Venezuela'})
s(15,**{W:'passaporte Vieira Chá-Chá'})
s(15,**{W:'passaporte Coelho Vera Cruz'})
s(10,**{W:'passaporte Augusta Vieira Venezuela'})
s(10,**{W:'passaporte Alfredo Vieira'})
