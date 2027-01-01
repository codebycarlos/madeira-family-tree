T='*.ContainsAllWords'
for p in PCLT02 PCLT03 PCLT01; do for w in Azevedo Simoa Florença; do python3 crop_fl/se.py "$T=$w" "CompleteUnitId.Like=PT/ABM/$p/002/*" "UnitDateInitial.LessThan=1660-01-01" | cut -c1-330; done; done
