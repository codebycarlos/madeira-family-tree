python3 crop_fl/se.py "CompleteUnitId.Like=PT/ABM/PCLT02/002/00002" | cut -c1-500
python3 crop_fl/se.py "*.ContainsAllWords=Gomes" "CompleteUnitId.Like=PT/ABM/PPTS02/002/*" "UnitDateInitial.LessThan=1627-01-01" | cut -c1-250
python3 crop_fl/se.py "*.ContainsAllWords=Gil" "CompleteUnitId.Like=PT/ABM/PPTS02/*" "UnitDateInitial.LessThan=1627-01-01" | cut -c1-250
python3 crop_fl/se.py "CompleteUnitId.Like=PT/ABM/PCLT07/00*/00001" | cut -c1-250
python3 crop_fl/get.py 98609
