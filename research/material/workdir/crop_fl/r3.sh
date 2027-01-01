T='*.ContainsAllWords'; U="UnitDateInitial.LessThan=1660-01-01"
s(){ timeout 60 python3 crop_fl/se.py "$T=$2" "CompleteUnitId.Like=PT/ABM/$1/*" "$U" | cut -c1-260; }
s PCLT01/002 Azevedo; s PCLT01/002 Florença; s PCLT03/002 Azevedo; s PCLT02/002 "António Margarida"; s PCLT01/002 "António Margarida"; s PCLT03/002 "António Margarida"
